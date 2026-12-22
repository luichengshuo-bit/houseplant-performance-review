"""Writes houseplant performance review line to entry.txt."""

import os

ENTRY_TEXT = "Core competency in neglect remains robust; employee successfully maintained my root-bound status for 14 quarters to foster a leaner, more scalable growth model."

def main():
    output_dir = "/output"
    fallback_dir = "."
    
    target_dir = output_dir
    try:
        os.makedirs(target_dir, exist_ok=True)
        file_path = os.path.join(target_dir, "entry.txt")
        # Test if we can write to /output
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        return
    except (PermissionError, OSError):
        pass

    os.makedirs(fallback_dir, exist_ok=True)
    fallback_path = os.path.join(fallback_dir, "entry.txt")
    with open(fallback_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
