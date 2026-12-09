"""Fill in the sha256 of every file listed in manifest.json, and check that the list and
the folders agree. Run it from anywhere before every commit that adds or changes an
audio file:  python tools/update_hashes.py
"""
import hashlib, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIO = {".flac", ".wav"}

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

manifest_path = ROOT / "manifest.json"
m = json.loads(manifest_path.read_text(encoding="utf-8"))
categories = {c["id"] for c in m["categories"]}
problems, listed = [], set()

for item in m["items"]:
    listed.add(item["file"])
    if item["category"] not in categories:
        problems.append(f'{item["id"]}: unknown category "{item["category"]}"')
    if not item["file"].startswith(item["category"] + "/"):
        problems.append(f'{item["id"]}: {item["file"]} is not in the {item["category"]}/ folder')
    path = ROOT / item["file"]
    if not path.is_file():
        problems.append(f'{item["id"]}: {item["file"]} does not exist')
        continue
    item["sha256"] = sha256(path)

for path in ROOT.rglob("*"):
    if path.suffix.lower() in AUDIO:
        rel = path.relative_to(ROOT).as_posix()
        if rel not in listed:
            problems.append(f"{rel} is not listed in manifest.json")

if problems:
    print("manifest.json NOT updated:\n  " + "\n  ".join(problems))
    sys.exit(1)
manifest_path.write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n",
                         encoding="utf-8", newline="\n")
print(f"manifest.json updated: {len(m['items'])} files hashed")
