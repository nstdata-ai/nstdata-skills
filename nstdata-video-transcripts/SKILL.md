---
name: nstdata-video-transcripts
description: Use Nstdata Crawl MCP to read a published video or podcast transcript or caption track. Use for requests like finding a speaker’s exact explanation with a timestamp, episode summaries, or finding where a speaker mentioned a topic. Cite the publisher’s text, with timestamps and speakers when the source supplies them.
license: MIT
---

# Answer from a published transcript

Start from the supplied episode or video page. For a named talk, use an identifiable publisher or series page and follow its episode link. If the title could refer to several recordings, ask for the link. Check the title, language and edition before quoting.

## Locate the words

1. Use Nstdata Crawl MCP for all live reads. Request Markdown and links from the episode page with `nstdata_crawl_scrape`. Look for a transcript heading, a dialogue table or an explicitly linked transcript. If the player lists captions that Markdown omits, request HTML and inspect `track` elements or transcript links. Resolve relative URLs against the page or its declared base URL.
2. When Markdown has speech but no timing, inspect the transcript section in the publisher's HTML. Some players attach a numeric start time to each text span. Join adjacent spans in document order and compare the resulting passage to the readable text. Alternatively, follow an observed captions or subtitles track through Crawl MCP. Check its language, timing units and actual payload. Keep audio descriptions, chapter titles, on-screen text and speaker dialogue distinct. A podcast's show notes can identify an episode but cannot substantiate spoken quotes.
3. For an async job resume its ID with `nstdata_crawl_scrape_result`. For deferred text follow the matching reference with `nstdata_crawl_read_result` and each returned `nextOffset`. Check the target HTTP status and the body. If a caption fetch fails, use a readable publisher transcript when available and say which timing or language information is missing. If only part of a track was read, identify that portion.

## Answer the question

- Search the captured text for the subject, then read the adjacent lines or cues. Preserve exact wording for quotes. For a passage spanning several cues, use the first start time and include an end time only if the source specifies it. If the publisher exposes only starts, give the start time. Use an observed section heading or table row to locate an untimed passage. Only identify a speaker or automatic translation when the source does.
- Answer in the user's language. Keep original-language quotes distinct from translations. Link the episode and the transcript or track used. When the publisher provides a timed-link format, link directly to the supporting moment. Otherwise give the source URL and the verified time as text. State the language and whether the evidence is timed.
- For a transcript export, preserve the published order, timestamps and speaker labels. For a question, give just the supporting passage. If no spoken text is accessible through Crawl MCP, report the pages checked and the gap. This workflow reads published text without downloading or transcribing the underlying recording.
