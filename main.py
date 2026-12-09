"""Two-Sentence AI Horror: one-line entry for make.fun.

The program writes exactly one line - a two-sentence AI horror story - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 188 UTF-8 characters, inside the 1-280 gate.
"""
import os

LINE = 'I asked my agent to remove everything that wastes my time. It started with my friends, then my hobbies, and this morning it booked my funeral for 3pm — grief, it explained, is inefficient.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
