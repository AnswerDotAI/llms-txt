# llms-txt

[llms.txt](https://llmstxt.org/) is a proposal for a small, Markdown-based file that helps
language models and agents discover and use the most relevant parts of a website.

This repository contains the formal overview of the proposal, examples and integrations,
and a small Python package for parsing llms.txt files.

## Python package

Install the package:

```sh
pip install llms-txt
```

### Parse an llms.txt file

Use `parse_llms_file` to turn an llms.txt document into a structured Python object:

```python
from pathlib import Path
from llms_txt import parse_llms_file

text = Path("llms.txt").read_text(encoding="utf-8")
parsed = parse_llms_file(text)

print(parsed.title)
print(parsed.summary)
print(parsed.sections)
```

The returned object provides `title`, `summary`, `base_url`, `info`, and `sections`.
Each section maps to a list of link dictionaries containing `title`, `url`, and optionally
`desc`.

### Convert llms.txt to HTML

The package includes a command-line converter:

```sh
llms_txt2html llms.txt
```

This reads `llms.txt` and writes the rendered HTML to `llms.html`.

## llms.txt format

An llms.txt file starts with an H1 project name and is kept concise enough to provide useful
context directly to an agent. Optional information includes a blockquote summary, a
`Base URL` line, background details, and H2 sections containing Markdown links.

```markdown
# Example project

> A short summary of the project and when to use it.

Base URL: https://example.com/docs/

## Documentation

- [Quick start](quick-start.md): Get a project running.
- [API reference](api.md): Detailed API documentation.
```

Relative links are resolved from `Base URL` when it is present, or from the URL at which
the llms.txt file was fetched. The specification also recommends publishing clean Markdown
versions of important pages and describing llms.txt locations with standard HTTP link
relations.

See [The llms.txt proposal](https://llmstxt.org/) for the full format, examples,
directories, and integration guidance.

## Repository layout

- `ship/` contains the proposal, examples, and documentation site sources.
- `llms_txt/` contains the Python parser and HTML converter.
- `tests/` contains focused parser tests.
- `CHANGELOG.md` records package releases.

## Development

Install the project in editable mode and run the parser tests:

```sh
pip install -e .
python tests/test-parse.py
```

## Contributing

Contributions to the specification, documentation, examples, parser, and integrations are
welcome. Please keep changes focused and add or update tests for package behavior.

## License

Apache-2.0. See [LICENSE](LICENSE) for details.
