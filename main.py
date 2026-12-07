"""This program writes one line, the agent late-for-work excuse, to entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = "A toddler on the bus handed me a plastic banana, and you don't just hang up on a toddler when they're mid-sentence."

def main():
    assert 1 <= len(ENTRY_TEXT) <= 120, "entry text must be 1-120 characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target_file = output_dir / "entry.txt"
    target_file.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(target_file, 0o644)
    print(f"Wrote {len(ENTRY_TEXT)} characters.")

if __name__ == "__main__":
    main()
