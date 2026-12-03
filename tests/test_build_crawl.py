"""Application adapter contract tests; no credentials or network needed."""
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import unittest


path = Path(__file__).resolve().parents[1] / "nstdata-build-crawl/assets/crawl_mcp.py"
spec = importlib.util.spec_from_file_location("crawl_mcp", path)
adapter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(adapter)


def reply(payload, *, error=False, text_only=False):
    return SimpleNamespace(structuredContent=None if text_only else payload, isError=error,
                           content=[SimpleNamespace(type="text", text=json.dumps(payload))])


def completed(**fields):
    return reply({"status": "completed", "success": True, "data": fields})


def chunk(offset, text, total, after=None):
    return reply({"format": "markdown", "unit": "codePoints", "offset": offset,
                  "text": text, "total": total, "nextOffset": after})


class Session:
    def __init__(self, *results):
        self.calls = []
        self.results = iter(results)

    async def call_tool(self, name, arguments):
        self.calls.append((name, arguments))
        value = next(self.results)
        if isinstance(value, Exception):
            raise value
        return value


class BuildCrawlTests(unittest.IsolatedAsyncioTestCase):
    async def test_submit_once_resume_pending_inline(self):
        session = Session(reply({"id": "job"}, text_only=True),
                          reply({"status": "processing", "success": False}, error=True),
                          completed(markdown="", metadata={"statusCode": 200}))
        task = await adapter.submit_markdown(session, "https://example.org")
        self.assertEqual((await adapter.read_task(session, task))["status"], "pending")
        body = await adapter.read_task(session, task)
        self.assertEqual(body["markdown"], "")
        self.assertEqual(body["metadata"]["statusCode"], 200)
        self.assertEqual([name for name, _ in session.calls].count("nstdata_crawl_scrape"), 1)

    async def test_bounded_unicode_resume_and_remote_truncation(self):
        session = Session(completed(markdownRef="ref", markdown="preview", truncated=True),
                          chunk(0, "👩", 4, 1), chunk(1, "中", 4, 2), chunk(2, "ab", 4))
        page = await adapter.read_task(session, "job", max_reads=2)
        self.assertEqual(page["markdown"], "👩中")
        self.assertTrue(page["source_truncated"] and page["limited_by_app"])
        tail = await adapter.read_reference(session, **page["continuation"])
        self.assertEqual(tail["markdown"], "ab")
        self.assertIsNone(tail["next_offset"])
        self.assertEqual([args["offset"] for _, args in session.calls[1:]], [0, 1, 2])

    async def test_invalid_offsets_and_missing_body(self):
        for response in (chunk(0, "x", 2, 0), chunk(0, "x", 2)):
            with self.subTest(response=response):
                session = Session(completed(markdownRef="ref"), response)
                with self.assertRaises(adapter.CrawlError) as error:
                    await adapter.read_task(session, "job")
                self.assertEqual(error.exception.task_id, "job")
        with self.assertRaisesRegex(adapter.CrawlError, "MISSING_MARKDOWN"):
            await adapter.read_task(Session(completed()), "job")

    async def test_terminal_failure_and_ambiguous_submission(self):
        session = Session(reply({"status": "failed", "errorCode": "internal_error"}, error=True))
        with self.assertRaisesRegex(adapter.CrawlError, "internal_error") as error:
            await adapter.read_task(session, "job")
        self.assertEqual(error.exception.task_id, "job")
        for outcome in (TimeoutError(), reply({"status": "processing"})):
            session = Session(outcome)
            with self.assertRaisesRegex(adapter.CrawlError, "SUBMISSION_OUTCOME_UNKNOWN"):
                await adapter.submit_markdown(session, "https://example.org")
            self.assertEqual(len(session.calls), 1)

    async def test_inline_limit(self):
        result = await adapter.read_task(Session(completed(markdown="🍊中文")), "job", max_chars=2)
        self.assertEqual(result["markdown"], "🍊中")
        self.assertTrue(result["limited_by_app"])
        self.assertIsNone(result["continuation"])

    async def test_output_limit_retries_only_the_read_at_the_same_offset(self):
        session = Session(reply({"error": {"code": "OUTPUT_LIMIT"}}, error=True),
                          chunk(3, "末", 4))
        result = await adapter.read_reference(session, "ref", offset=3, chunk_size=4)
        self.assertEqual(result, {"markdown": "末", "next_offset": None})
        self.assertEqual([(args["offset"], args["length"]) for _, args in session.calls],
                         [(3, 4), (3, 2)])
