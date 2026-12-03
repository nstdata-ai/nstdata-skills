"""Application-side Markdown extraction with an initialized Nstdata MCP client session."""
from contextlib import asynccontextmanager
import json


@asynccontextmanager
async def hosted_session(api_key):
    """For server-side applications using the Python MCP SDK 1.30.x."""
    import httpx
    from mcp import ClientSession
    from mcp.client.streamable_http import streamable_http_client

    if not api_key:
        raise ValueError("Missing Nstdata API key")
    async with httpx.AsyncClient(headers={"X-API-Key": api_key}, follow_redirects=False) as http:
        async with streamable_http_client("https://mcp.nstdata.io/crawl", http_client=http) as streams:
            async with ClientSession(streams[0], streams[1]) as session:
                await session.initialize()
                yield session


class CrawlError(RuntimeError):
    """Machine-readable error code and task identity, without raw credentials or refs."""

    def __init__(self, code, task_id=None):
        super().__init__(code)
        self.code = code
        self.task_id = task_id


async def _call(session, name, arguments):
    reply = await session.call_tool(name, arguments)
    data = getattr(reply, "structuredContent", None)
    if data is None:
        texts = [item.text for item in reply.content if item.type == "text"]
        if len(texts) == 1:
            try:
                data = json.loads(texts[0])
            except ValueError:
                pass
    task_id = arguments.get("taskId")
    if not isinstance(data, dict):
        raise CrawlError("INVALID_MCP_RESULT", task_id)
    task_id = task_id or data.get("id")
    error = data.get("error")
    if error or data.get("status") in ("failed", "expired"):
        code = error.get("code") if isinstance(error, dict) else None
        recovery = error.get("recovery") if isinstance(error, dict) else None
        if isinstance(recovery, dict):
            task_id = task_id or recovery.get("taskId") or recovery.get("id")
        raise CrawlError(code or data.get("errorCode") or data.get("status") or "TOOL_ERROR", task_id)
    pending_lookup = name == "nstdata_crawl_scrape_result" and data.get("status") in (
        "pending", "processing", "scraping"
    )
    if (reply.isError or data.get("success") is False) and not pending_lookup:
        raise CrawlError(data.get("errorCode") or "TOOL_ERROR", task_id)
    return data


async def submit_markdown(session, url):
    """Call once per application job and persist the returned ID immediately."""
    try:
        result = await _call(session, "nstdata_crawl_scrape", {
            "url": url, "mode": "async", "formats": ["markdown"], "options": {"onlyMainContent": True},
        })
    except CrawlError as exc:
        if not exc.task_id and exc.code in ("INVALID_MCP_RESULT", "TIMEOUT", "CANCELLED",
                                            "OUTPUT_LIMIT", "RESPONSE_LIMIT"):
            raise CrawlError("SUBMISSION_OUTCOME_UNKNOWN", exc.task_id) from exc
        raise
    except Exception as exc:
        raise CrawlError("SUBMISSION_OUTCOME_UNKNOWN") from exc
    task_id = result.get("id")
    if not isinstance(task_id, str) or not task_id.strip():
        raise CrawlError("SUBMISSION_OUTCOME_UNKNOWN")
    return task_id


async def read_reference(session, ref, *, offset=0, max_chars=32000, chunk_size=4000, max_reads=16):
    """Read a bounded suffix. Append its text once; resume at its returned next_offset."""
    if type(offset) is not int or offset < 0 or type(max_chars) is not int or max_chars <= 0:
        raise ValueError("Invalid offset or character budget")
    if type(chunk_size) is not int or chunk_size <= 0:
        raise ValueError("Invalid chunk size")
    if type(max_reads) is not int or max_reads <= 0:
        raise ValueError("Invalid read budget")
    parts = []
    remaining = max_chars
    total = None
    while remaining and max_reads:
        length = min(remaining, chunk_size)
        max_reads -= 1
        try:
            chunk = await _call(session, "nstdata_crawl_read_result", {
                "ref": ref, "format": "markdown", "offset": offset, "length": length,
            })
        except CrawlError as exc:
            if exc.code != "OUTPUT_LIMIT" or length == 1 or not max_reads:
                raise
            chunk_size = max(1, length // 2)
            continue
        text = chunk.get("text")
        reported_total = chunk.get("total")
        if (chunk.get("format") != "markdown" or chunk.get("unit") != "codePoints"
                or chunk.get("offset") != offset or type(reported_total) is not int
                or (total is not None and reported_total != total)
                or not isinstance(text, str) or len(text) > length):
            raise CrawlError("INVALID_MARKDOWN_CHUNK")
        total = reported_total
        end = offset + len(text)
        after = chunk.get("nextOffset")
        if end > total or (after is None and end != total):
            raise CrawlError("INCOMPLETE_MARKDOWN_CHUNK")
        if after is not None and (type(after) is not int or after != end or end <= offset or end >= total):
            raise CrawlError("INVALID_MARKDOWN_OFFSET")
        parts.append(text)
        if after is None:
            return {"markdown": "".join(parts), "next_offset": None}
        offset = after
        remaining -= len(text)
    return {"markdown": "".join(parts), "next_offset": offset}


async def read_task(session, task_id, *, max_chars=32000, chunk_size=4000, max_reads=16):
    """Look up an existing task once. Return pending, inline Markdown or a bounded ref read."""
    if type(max_chars) is not int or max_chars <= 0:
        raise ValueError("Invalid character budget")
    result = await _call(session, "nstdata_crawl_scrape_result", {"taskId": task_id})
    status = result.get("status")
    if status in ("pending", "processing", "scraping"):
        return {"status": "pending", "task_id": task_id}
    data = result.get("data")
    if status != "completed" or not isinstance(data, dict):
        raise CrawlError("UNEXPECTED_JOB_STATE", task_id)
    ref = data.get("markdownRef")
    continuation = None
    if ref:
        try:
            part = await read_reference(session, ref, max_chars=max_chars, chunk_size=chunk_size,
                                        max_reads=max_reads)
        except CrawlError as exc:
            raise CrawlError(exc.code, task_id) from exc
        markdown = part["markdown"]
        capped = part["next_offset"] is not None
        if capped:
            continuation = {"ref": ref, "offset": part["next_offset"]}
    elif isinstance(data.get("markdown"), str):
        markdown = data["markdown"][:max_chars]
        capped = len(data["markdown"]) > max_chars
    else:
        raise CrawlError("MISSING_MARKDOWN", task_id)
    return {"status": "completed", "task_id": task_id, "markdown": markdown,
            "metadata": data.get("metadata") or {}, "source_truncated": data.get("truncated"),
            "limited_by_app": capped, "continuation": continuation}
