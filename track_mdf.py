import json
import subprocess
from pathlib import Path
import tomllib


def _collect_toml_commit_info() -> dict[str, tuple[str, str]]:
    """
    :return: {"toml_rel_path": ("author", "date"), ...}
    """
    info: dict[str, tuple[str, str]] = {}

    cmd = ["git", "-c", "core.quotePath=false", 
           "log", "--format=%x1e%an%x1f%aI", "--name-only"]
    out = subprocess.check_output(cmd,  text=True, encoding="utf-8")

    for record in out.split("\x1e"):
        record = record.strip()
        if not record:
            continue
        header, *files = record.splitlines()
        author, date = header.split("\x1f", 1)
        for f in files:
            f = f.strip()
            if f.endswith(".toml") and f not in info:
                info[f] = (author, date)
    return info


def _collect_toml_info() -> dict[str, tuple[int, str, str, str]]:
    """
    :return: {"toml_rel_path": ("albums_num", "description", "author", "date"), ...}
    """
    commit_info = _collect_toml_commit_info()
    info: dict[str, tuple[int, str, str, str]] = {}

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
        info[rel_path] = (albums_num, description.strip(), *commit_info[rel_path])

    return info

if __name__ == "__main__":
    info = _collect_toml_info()
    Path("track_mdf.json").write_text(json.dumps(info, ensure_ascii=False, indent=4), encoding="utf-8")

