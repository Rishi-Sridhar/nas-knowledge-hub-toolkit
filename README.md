# NAS Knowledge Hub Toolkit

NAS Knowledge Hub indexes homelab documentation and media metadata locally. It combines structured search, source citations, a web workspace, Android access, and read-only MCP tools for agents.

[Architecture and setup](docs/architecture.md) · [Synthetic dashboard demo](demo/index.html)

![Knowledge Hub web showcase with synthetic results and citations](docs/images/web.png)

## What the project implements

- Document validation, scheduled refresh, versioned indexes, and cited retrieval.
- Core web workspace, a separate web UI, an Android client, and read-only MCP interfaces.
- Windows model, speech, and embedding services that can be deployed separately.
- Local access controls and an operator-reviewed path for activating new corpus generations.

## Try the offline example

Use Python 3.10 or newer. The example uses SQLite FTS5 and synthetic JSONL data. It creates a local search index and returns document IDs you can use to trace results to their source.

```sh
python scripts/search_corpus.py examples/documents.jsonl refresh
```

For the full architecture, budget separate disk space for source documents, indexes, and optional model weights. Start with a synthetic corpus and loopback services before configuring an authenticated ingress. See [setup and troubleshooting](docs/architecture.md).

The preview images are browser renders of a synthetic showcase. [Mobile preview](docs/images/mobile.png) · [MIT license](LICENSE)

