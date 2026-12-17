"""JSON cleanup entry: writes a Node 22 program, under 1000 characters."""
import os
from pathlib import Path

ENTRY = """const chunks = [];
process.stdin.on('data', (chunk) => chunks.push(chunk));
process.stdin.on('end', () => {
  const input = Buffer.concat(chunks).toString('utf8').trim();
  const records = JSON.parse(input || '[]');
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  const cleaned = [...firstById.values()].sort((a, b) => a.id - b.id);
  process.stdout.write(JSON.stringify(cleaned));
});"""


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
