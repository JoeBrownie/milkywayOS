"""Ersetzt einen Begriff in allen Übersetzungen: rename_in_mo.py <Katalog> <alt> <neu>"""
import struct
import sys
from pathlib import Path

name, old, new = sys.argv[1], sys.argv[2].encode(), sys.argv[3].encode()
changed = 0
for path in Path("/usr/share/locale").glob(f"*/LC_MESSAGES/{name}.mo"):
    data = path.read_bytes()
    magic, _, count, ids, strs = struct.unpack_from("<5I", data)
    assert magic == 0x950412DE, path
    read = lambda table, i: (lambda n, o: data[o:o + n])(*struct.unpack_from("<2I", data, table + 8 * i))
    pairs = [(read(ids, i), read(strs, i)) for i in range(count)]
    fresh = [(k, v.replace(old, new) if k else v) for k, v in pairs]
    if fresh == pairs:
        continue
    offset, blob, tables = 28 + 16 * count, b"", ([], [])
    for column in (0, 1):
        for pair in fresh:
            tables[column].append((len(pair[column]), offset + len(blob)))
            blob += pair[column] + b"\0"
    head = struct.pack("<7I", magic, 0, count, 28, 28 + 8 * count, 0, 28 + 16 * count)
    path.write_bytes(head + b"".join(struct.pack("<2I", *e) for t in tables for e in t) + blob)
    changed += 1
print(f"{name}: {changed} Übersetzungen angepasst")
