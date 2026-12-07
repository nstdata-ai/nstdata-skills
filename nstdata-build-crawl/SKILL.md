---
name: nstdata-build-crawl
description: Integrate URL-to-Markdown extraction into an existing application, backend or job worker using Nstdata Crawl MCP. Use when a developer wants working project code for page submission, async job resumption or long Markdown responses. A one-off request to read a URL belongs to the web scraping workflow.
license: MIT
---

# Build URL-to-Markdown into an application

Deliver a working change at the application's normal entry point, with a reproducible check. Use Nstdata Crawl MCP for live retrieval. The user may say “Add a URL-to-Markdown endpoint to my service and resume fetching the result after a timeout.”

## Connect the application

Inspect the project's language, MCP client, job storage, authentication, request timeouts and the caller's expected response. Reuse its existing patterns. Keep the submitted URL and observed title/HTTP status with the output. Apply the project's access and URL policies to the feature.

Use an existing initialized MCP session when available. For a hosted connection, use Streamable HTTP at `https://mcp.nstdata.io/crawl`. An interactive host can authorize via OAuth. A server-side application with an Nstdata API key supplies it through protected configuration in the `X-API-Key` header. Bearer tokens are for OAuth. Keep application credentials on the server. The developer's chat connection and their deployed application's connection have separate credentials. [Nstdata connection guide](https://docs.nstdata.io/docs/mcp-server)

Initialize the session and discover tools (following tool-list pagination if present). A setup-only check ends at discovery. For extraction, inspect the registered schemas for `nstdata_crawl_scrape`, `nstdata_crawl_scrape_result` and `nstdata_crawl_read_result`. Use the names exposed by that connection.

## Implement the job lifecycle

- For one URL, request Markdown and main content by default. Use async submission for a slow page, a queued feature or a resumable request. An existing synchronous endpoint with a short deadline can use sync for single-page reads and still handle deferred body references.
- Before submitting, claim the application's job once using its existing concurrency control. Save the returned task ID with the source URL immediately. On timeout, lost acknowledgement or a crash before the ID is stored, mark the submission outcome unknown. Reconcile that job before issuing another potentially billable submission.
- For a known task ID, read the result. Return pending to the caller or schedule the next lookup with backoff within the application's deadline. Processing may carry `success: false`. Preserve terminal error codes and the known ID. Inspect target HTTP status and page content before using the result as a successful business record.
- Prefer the returned Markdown reference if present; otherwise accept inline Markdown, including an empty string. For a reference, follow actual `nextOffset` values in Unicode code points. Keep task and storage identities distinct. Save appended text and its next offset together if the worker checkpoints. A local output limit and the service's `truncated` flag describe separate conditions. Keep opaque references in private job state.
- Bound the job's wall time, read calls and total output across resumptions. If a read fails, use the last committed checkpoint. On `OUTPUT_LIMIT` during a chunk read, reduce the chunk length at the same offset. An inline response shortened by the application can be reread with a larger authorized budget on the same task.

## Python reference

The bundled [application adapter](assets/crawl_mcp.py) uses an initialized Python MCP ClientSession. Its hosted helper was tested with the `mcp` package 1.30.0 and uses `httpx`. Reuse the project's compatible dependencies or declare them in its existing manifest. Import the adapter functions from the module after copying it into the application. Other languages can use the same three MCP operations with their existing clients.

```python
async with hosted_session(api_key) as session:
    task_id = await submit_markdown(session, url)
    await jobs.save_task_id(job_id, task_id)
```

In a later request or worker, reload the saved ID. This lookup never creates a new job:

```python
page = await read_task(session, task_id, max_chars=32_000)
if page["status"] == "completed":
    await jobs.save_result(job_id, page)
```

Here `jobs` represents the project's storage. For a bounded reference read that returns a continuation, pass its `ref` and `offset` to `read_reference` with the remaining job budget and append the returned suffix once. An application that exposes Markdown publicly should omit private continuation data from its response.

## Verify the integration

Exercise the real application call path. Include a pending lookup followed by completion, an inline body, a Unicode reference spanning multiple chunks, a terminal error, and an ambiguous submission without automatic resubmission. Verify that the response includes the requested Markdown and source, or an explicit pending, limited or failed result. For an authorized hosted smoke test, report the target, HTTP status and observed body; identify which checks used the application's own credentials and which used a test session.
