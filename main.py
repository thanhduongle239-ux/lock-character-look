"""Write the character-consistency video formula entry to /output/entry.txt."""
import pathlib

def main() -> None:
    text = pathlib.Path(__file__).with_name("ENTRY.txt").read_text(encoding="utf-8")
    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")
    print(f"Lock the Character, Lock the Look: {len(text)} chars.")

if __name__ == "__main__":
    main()
