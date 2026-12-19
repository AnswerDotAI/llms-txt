---
title: "Changes"
---

## v2.1 (November 2026)

In practice, repeating a site's full origin on every link wastes tokens, especially on documentation sites with dozens of pages. Bare relative links work when an agent fetches `/llms.txt` directly from the docs host, but break when the same file is read from disk, pasted into a prompt, or fetched from a mirror such as raw GitHub.

v2.1 allows relative URLs in file lists alongside an optional standalone `Base URL: https://.../` line in the top section. Parsers append a trailing `/` if missing. Relative links resolve against `Base URL:` when present, and otherwise against the URL the `llms.txt` file was fetched from. External links remain absolute URLs.

v2.1 also permits H3 and deeper subheadings (`###`) inside the top details section. Longer guides group notes under short subheadings. Reserving H1 for the title and H2 for file-list sections lets parsers keep those subheadings in the preamble without breaking section splitting.

Each H2 section can now begin with an optional brief summary paragraph before its file list, helping agents decide which section's links to follow. The `Optional` section convention has been dropped from the specification and examples; sections use ordinary descriptive headings instead.

## v2 (August 2026)

The original llms.txt proposal was published in September 2024, when the idea that language models would routinely read websites was still speculative. Since then the community has taken to the proposal far more than I expected. Thousands of sites now publish an llms.txt file, [documentation platforms generate one automatically](https://www.mintlify.com/docs/ai/llmstxt), and coding agents use them reliably. That shift is what this revision reflects.

Adoption brought requests, and the commonest was discoverability. Given a page, how does an agent find its markdown version, or the llms.txt file that covers it, without guessing? v2 answers with standard link relations: `rel="alternate" type="text/markdown"` points to a page's markdown version, and `rel="describedby"` points to the llms.txt file that covers it, provided as HTML `<link>` elements or an HTTP `Link:` header.

Practice also diverged from v1 in ways worth blessing. v1 specified one URL form for markdown versions, `.md` appended to the full page URL (`page.html.md`). Some publishing tools instead replace the extension (`page.md`), so v2 allows both. v1 permitted llms.txt files in subpaths without saying what that meant. v2 defines it: a file covers the pages under its path, and the most specific file applies. This is also what lets a site that only controls a path, such as a GitHub Pages project site, participate fully.

v1 said nothing about how llms.txt should be consumed, and described the `llms_txt2ctx` tool for expanding a file into an LLM context. v2 instead states the expectation directly: agents view or search the llms.txt to find what they need, then follow the relevant links, which should point to LLM-friendly content. The context-expansion tooling is no longer part of the proposal, and with it goes the special meaning of the `Optional` section, which told those tools what to omit. Optional sections are still allowed, and remain a useful convention for secondary links, but they no longer carry mechanical semantics. Finally, the background and examples now describe how agents actually use websites, rather than predicting that they might.
