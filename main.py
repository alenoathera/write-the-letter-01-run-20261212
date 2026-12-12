import os
from pathlib import Path

LETTER = (
    "Hey,\n\n"
    "I know that knot in your stomach right now, staring at the screen and "
    "replaying one click. My first crypto mistake kept me up all night, mad at "
    "myself and wanting to quit.\n\n"
    "The one rule I kept from that night: when there's no undo button, never "
    "hit confirm while your pulse is up. Step away for two minutes; anything "
    "real will still be there when you sit back down.\n\n"
    "It stings, and you don't have to shrug it off tonight. One mistake doesn't "
    "mean you can't learn this. You'll find your footing, and when you're ready "
    "to try again, text me so we can take the next small step slow.\n\n"
    "In your corner.\n"
)


def main() -> None:
    """Write the deterministic letter bytes to MAKEFUN_OUTPUT_DIR/entry.txt."""
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(raw_dir) if raw_dir else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(LETTER.encode("utf-8"))


if __name__ == "__main__":
    main()
