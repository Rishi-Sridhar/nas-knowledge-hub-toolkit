"""Search a synthetic or operator-supplied JSONL corpus using in-memory SQLite FTS5."""
import argparse
import json
from pathlib import Path
import re
import sqlite3


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("corpus", type=Path)
    parser.add_argument("query")
    args = parser.parse_args()
    words = re.findall(r"\w+", args.query)
    if not words or len(words) > 12:
        parser.error("provide between one and twelve search terms")
    documents = {}
    try:
        for line in args.corpus.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            document_id, title, text = (row[key] for key in ("id", "title", "text"))
            if not all(isinstance(value, str) and value.strip() for value in (document_id, title, text)):
                raise ValueError("id, title and text must be nonempty strings")
            if document_id in documents:
                raise ValueError(f"duplicate document ID {document_id}")
            documents[document_id] = (title, text)
        with sqlite3.connect(":memory:") as database:
            database.execute("CREATE VIRTUAL TABLE documents USING fts5(id UNINDEXED, title, text)")
            database.executemany("INSERT INTO documents VALUES (?, ?, ?)",
                                 ((key, *value) for key, value in documents.items()))
            query = " AND ".join(f'"{word}"' for word in words)
            rows = database.execute("SELECT id, title FROM documents WHERE documents MATCH ? ORDER BY rank LIMIT 10", (query,))
            print(json.dumps([{"id": key, "title": title} for key, title in rows], indent=2))
    except (OSError, KeyError, TypeError, ValueError, sqlite3.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

