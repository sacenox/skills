import datetime
import json
import pathlib
import re


def versions(root):
    return sorted(int(m[1]) for p in root.glob("v*.json") if (m := re.fullmatch(r"v(\d+)\.json", p.name)))


def read(path):
    return json.loads(path.read_text()) if path.is_file() else None


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2))


def latest(root):
    vs = versions(root)
    return vs[-1] if vs else 0


def workflow(root):
    return read(root / f"v{latest(root)}.json")


def run_dir(root):
    return root / f"run-v{latest(root)}"


def now():
    return datetime.datetime.now().isoformat(timespec="seconds")
