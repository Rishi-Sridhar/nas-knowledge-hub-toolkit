# Architecture and setup

~~~mermaid
flowchart LR
    Docs["Operator-selected documents and metadata"] --> Refresh["Validated refresh"]
    Refresh --> Index["Accepted corpus and index generation"]
    Index --> Retrieval["Search and cited retrieval"]
    Retrieval --> Web["Web and Android"]
    Retrieval --> MCP["Read-only MCP"]
    Retrieval --> GPU["Optional local model, transcription, embedding"]
~~~

## Deployment outline

1. Prepare a synthetic corpus and run the SQLite example. Use one stable ID per document and record a source in each row.
2. For a full installation, keep the source corpus and generated data outside the application checkout. Give the indexing account write access and grant serving components read access to the published generation.
3. Configure web and Android to reach an authenticated HTTPS ingress. Give MCP readers a separate least-privilege identity. Expose local inference only to authorized clients.
4. Verify that retrieval returns sources before enabling refresh automation. Keep the previous generation available for rollback.

## Troubleshooting

- Empty search results often indicate a mismatched generation, a missing corpus or a search with no indexed matches.
- If citation lookup fails, verify document IDs across index and source generation.
- For Windows accelerator errors, check driver compatibility and model loading independently of the web interface.

