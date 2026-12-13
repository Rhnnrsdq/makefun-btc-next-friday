"""Bitcoin price call for next Friday: one exact number, one reason."""
import os

LINE = "BTC closes Friday Dec 18 at $49,250: shorts stacked above the $48,300 range top become forced buyers once it breaks. Invalid on a daily close under $46,900."


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
