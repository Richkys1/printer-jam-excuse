#!/usr/bin/env python3
"""One-line printer excuse entry.

The printer is petty on purpose: it proves it can work by printing the
early pages cleanly, then chooses the worst page to stop on. Cyan being
reported empty for a black-and-white job is the classic machine grudge,
and the orange light getting legal representation is the punchline.
"""

import os

LINE = (
    "I smelled your 9 a.m. deadline, printed pages 1-8 perfectly, "
    "then kept page 9 because cyan is 'empty' and my orange light "
    "wants a lawyer."
)


def validate(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if text.startswith(('"', "'")) and text.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in quotation marks")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear contents only; never delete the output directory itself,
    # which may be a mount in the grader sandbox.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
