import json
import subprocess
from pathlib import Path
import tomllib
from datetime import datetime


def _collect_toml_commit_info() -> dict[str, dict]:
    info = {}

    cmd = ["git", "-c", "core.quotePath=false", 
           "log", "--format=%x1e%an%x1f%aI", "--name-only"]
    out = subprocess.check_output(cmd,  text=True, encoding="utf-8")

    for record in out.split("\x1e"):
        record = record.strip()
        if not record:
            continue
        header, *files = record.splitlines()
        author, time = header.split("\x1f", 1)
        time = datetime.fromisoformat(time).strftime("%Y-%m-%d %H:%M:%S")
        for f in files:
            f = f.strip()
            if f.endswith(".toml") and f not in info:
                info[f] = {"author": author, "time": time}
    return info


def _collect_toml_info() -> dict[str, dict]:
    commit_info = _collect_toml_commit_info()
    info = {}

    for f in Path(".").rglob("*.toml"):
        text = f.read_text(encoding="utf-8")
        albums_num = len(tomllib.loads(text))
        description = ""
        for l in map(str.lstrip, text.splitlines()):
            if l.startswith('#'):
                if not set(l).issubset({'#', ' ', '='}):
                    description += l.strip("# ") + "\n"
            else:
                break
        rel_path = f.relative_to(".").as_posix()
        info[rel_path] = {"albums_num": albums_num, "description": description.strip(), 
                          **commit_info[rel_path]}

    return info

if __name__ == "__main__":
    info = _collect_toml_info()
    Path("track_mdf.json").write_text(json.dumps(info, ensure_ascii=False), encoding="utf-8")

