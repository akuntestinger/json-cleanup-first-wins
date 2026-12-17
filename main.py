"""JSON Cleanup Sprint — writes the entry program to /output/entry.txt.

The entry is a Node.js 22 JavaScript program (standard library only) that
reads a JSON array of objects from stdin, keeps the first record for each
id, sorts the survivors by ascending numeric id, and writes the resulting
JSON array to stdout with every field preserved.
"""

import os

ENTRY = """const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();

for (const record of records) {
  // First record per id wins; later duplicates are dropped.
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Direct comparison: exact for negatives and large safe integers.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
