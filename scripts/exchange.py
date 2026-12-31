"""Prepare and collect one ChatGPT writing request. Local files only, no dependencies."""
import argparse
import hashlib
import json
import re
import secrets
import sys
from pathlib import Path

GUIDE = Path(__file__).resolve().parents[1] / "references" / "writer.md"
FIELDS = {
    "brief": "Author's assignment",
    "method": "Algorithm design and implementation status",
    "results": "Experimental observations and limits",
    "sources": "Source excerpts, verified references and other evidence",
    "draft": "Existing copy for revision",
}
ABSENT = {
    "method": "No design record supplied. Do not infer implementation details.",
    "results": "No experimental evidence supplied. Do not report measured outcomes.",
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_text(path):
    if not path.is_file():
        raise ValueError(f"Expected a regular file at {path}")
    value = path.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")
    if not value.strip() or "\x00" in value:
        raise ValueError(f"Expected nonempty UTF-8 text at {path}")
    return value


def save(path, data):
    with path.open("x", encoding="utf-8", newline="\n") as f:
        f.write(data)


def markers(tag):
    return [f"{label} {tag}" for label in ("BEGIN DRAFT", "BEGIN NOTES", "END RESPONSE")]


def prepare(args):
    tag = "W-" + secrets.token_hex(6)
    sections = [f"Writing request {tag}", read_text(GUIDE).strip()]
    manifest = {"id": tag, "inputs": {}}
    for field, title in FIELDS.items():
        path = getattr(args, field)
        if path is None:
            if field in ABSENT:
                sections.append(ABSENT[field])
            continue
        # Use the same normalized text for the prompt and its local fingerprint.
        path = path.absolute()
        body = read_text(path)
        manifest["inputs"][field] = {"path": str(path), "hash": digest(body.encode())}
        sections.append(f"## {title}\n\n{body.strip()}")
    start, notes, end = markers(tag)
    sections.append(
        "Reply in this order. Use each marker on its own plain line, exactly once. "
        "Replace the bracketed instructions and omit any wrapper or preamble.\n\n"
        f"{start}\n[Reader copy]\n{notes}\n[Evidence links and material gaps]\n{end}"
    )
    prompt = "\n\n".join(sections) + "\n"
    manifest["request"] = digest(prompt.encode())
    args.folder.mkdir(parents=True, exist_ok=False)
    save(args.folder / "request.md", prompt)
    save(args.folder / "local.json", json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(f"{tag} prepared locally. Review {args.folder / 'request.md'} before sending.")


def check(folder):
    # Only open a manifest produced locally for this round, never one from a chat.
    info = json.loads(read_text(folder / "local.json"))
    if not re.fullmatch(r"W-[0-9a-f]{12}", info["id"]):
        raise ValueError("Invalid local request ID.")
    if digest(read_text(folder / "request.md").encode()) != info["request"]:
        raise ValueError("The outgoing message changed. Prepare a new round.")
    for field, item in info["inputs"].items():
        if digest(read_text(Path(item["path"])).encode()) != item["hash"]:
            raise ValueError(f"Stale {field} input. Review the change and prepare a new round.")
    return info["id"]


def collect(args, tag):
    reply = read_text(args.reply).strip()
    start, notes, end = markers(tag)
    lines = reply.splitlines()
    control = [line.strip() for line in lines]
    expected = [start, notes, end]
    found = [s for s in control if re.fullmatch(r"(?:BEGIN DRAFT|BEGIN NOTES|END RESPONSE) W-\S+", s)]
    if found != expected or control[0] != start or control[-1] != end:
        raise ValueError("Wrong, repeated or incomplete response markers. Check the assistant turn.")
    split = control.index(notes)
    draft = "\n".join(lines[1:split]).strip()
    evidence = "\n".join(lines[split + 1:-1]).strip()
    if not draft or not evidence or draft == "[Reader copy]" or evidence == "[Evidence links and material gaps]":
        raise ValueError("No usable draft or notes. Inspect the original reply.")
    out = args.folder / "received"
    out.mkdir(exist_ok=False)
    save(out / "draft.md", draft + "\n")
    save(out / "notes.md", evidence + "\n")
    print(f"Collected {tag} in {out}. Content and provenance still require review.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="action", required=True)
    for name in ("prepare", "check", "collect"):
        mode = modes.add_parser(name)
        mode.add_argument("folder", type=Path, help="Private local directory for this round")
        if name == "prepare":
            for field, title in FIELDS.items():
                mode.add_argument("--" + field, required=(field == "brief"), type=Path, help=title)
        if name == "collect":
            mode.add_argument("reply", type=Path, help="Only the matching assistant reply, UTF-8")
    args = parser.parse_args()
    if args.action == "prepare":
        prepare(args)
    else:
        tag = check(args.folder)
        if args.action == "check":
            print(f"Unchanged local writing inputs for {tag}.")
        else:
            collect(args, tag)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Exchange stopped. {exc}", file=sys.stderr)
        sys.exit(1)
