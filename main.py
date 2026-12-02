import json, os, pathlib, re

SPAN = 140


def pour():
    jar = pathlib.Path(__file__).resolve().parent / "entry.txt"
    water = jar.read_text(encoding="utf-8").strip()
    return re.sub(r"\s+", " ", water)


def audit(text):
    if not text.strip():
        raise SystemExit("empty answer")
    if len(text) > SPAN:
        raise SystemExit("answer spills past limit")
    return len(text)


def main():
    answer = pour()
    size = audit(answer)
    glass = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    glass.mkdir(parents=True, exist_ok=True)
    (glass / "entry.txt").write_bytes(answer.encode("utf-8") + b"\n")
    staged = (glass / "entry.txt").read_bytes()
    if staged != answer.encode("utf-8") + b"\n":
        raise SystemExit("round trip mismatch")
    print(json.dumps({"chars": size, "poured": True, "well": "air-r62"}))


if __name__ == "__main__":
    main()
