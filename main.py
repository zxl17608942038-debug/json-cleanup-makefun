"""Entry for make.fun: JSON Cleanup Sprint."""
import os
from pathlib import Path

LINE = "const chunks = [];\nprocess.stdin.on('data', (chunk) => chunks.push(chunk));\nprocess.stdin.on('end', () => {\n  const records = JSON.parse(Buffer.concat(chunks).toString('utf8') .trim() || '[]');\n  const firstById = new Map();\n  for (const record of records) {\n    if (!firstById.has(record.id)) firstById.set(record.id, record);\n  }\n  const cleaned = [...firstById.values()].sort((a, b) => a.id - b.id);\n  process.stdout.write(JSON.stringify(cleaned));\n});"

def write_entry():
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    write_entry()
