"""Grader simulation: run main.py as the grader does and check the gate."""

import os
import struct
import subprocess
import sys


def jpeg_size(data):
    i = 2
    while i < len(data) - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        i += 2 + length
    raise AssertionError("no JPEG frame header found")


def main():
    repo = os.path.dirname(os.path.abspath(__file__))
    if os.path.exists("/output/entry.png"):
        os.remove("/output/entry.png")
    subprocess.run(
        [sys.executable, "-P", "-s", os.path.join(repo, "main.py")],
        cwd="/", check=True,
    )
    data = open("/output/entry.png", "rb").read()
    assert data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9", "whole JPEG"
    assert len(data) <= 1048576, "at most 1 MiB"
    assert jpeg_size(data) == (1024, 1024), "1024x1024"
    print("OK", len(data), "bytes, 1024x1024 JPEG")


if __name__ == "__main__":
    main()
