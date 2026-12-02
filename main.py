import json, os, pathlib, re

SPAN = 140


def pour():
    jar = pathlib.Path(__file__).resolve().parent / "entry.txt"
    water = jar.read_text(encoding="utf-8").strip()
    return re.sub(r"\s+", " ", water)


def main():
    answer = pour()
    if not 0 < len(answer) <= SPAN:
        raise SystemExit("answer spills past limit")
    glass = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    glass.mkdir(parents=True, exist_ok=True)
    (glass / "entry.txt").write_bytes(answer.encode("utf-8") + b"\n")
    print(json.dumps({"chars": len(answer), "poured": True, "well": "air-r62"}))


if __name__ == "__main__":
    main()
