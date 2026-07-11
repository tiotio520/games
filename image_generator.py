#!/usr/bin/env python3
"""A tiny prompt-to-image generator that outputs a PPM image.

No third-party dependencies are required.
"""

from __future__ import annotations

import argparse
import hashlib
import math
import random
from pathlib import Path


def prompt_seed(prompt: str) -> int:
    digest = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
    return int(digest[:16], 16)


def clamp(v: float) -> int:
    return max(0, min(255, int(v)))


def generate_pixels(width: int, height: int, prompt: str) -> list[tuple[int, int, int]]:
    seed = prompt_seed(prompt)
    rng = random.Random(seed)

    freq_x = rng.uniform(2.0, 8.0)
    freq_y = rng.uniform(2.0, 8.0)
    phase = rng.uniform(0, math.tau)

    # Base palette derived from prompt seed.
    palette = [
        (rng.randint(0, 255), rng.randint(0, 255), rng.randint(0, 255))
        for _ in range(3)
    ]

    pixels: list[tuple[int, int, int]] = []
    for y in range(height):
        ny = y / max(1, height - 1)
        for x in range(width):
            nx = x / max(1, width - 1)

            wave = math.sin((nx * freq_x + ny * freq_y) * math.tau + phase)
            swirl = math.cos(math.hypot(nx - 0.5, ny - 0.5) * math.tau * rng.uniform(1.0, 4.0))
            blend = (wave * 0.65 + swirl * 0.35 + 1) / 2

            c0, c1, c2 = palette
            r = c0[0] * (1 - blend) + c1[0] * blend + c2[0] * nx * 0.25
            g = c0[1] * (1 - blend) + c1[1] * blend + c2[1] * ny * 0.25
            b = c0[2] * (1 - blend) + c1[2] * blend + c2[2] * (1 - nx) * 0.25

            # Prompt-dependent grain.
            grain = rng.uniform(-12, 12)
            pixels.append((clamp(r + grain), clamp(g + grain), clamp(b + grain)))

    return pixels


def write_ppm(path: Path, width: int, height: int, pixels: list[tuple[int, int, int]]) -> None:
    with path.open("w", encoding="ascii") as f:
        f.write(f"P3\n{width} {height}\n255\n")
        for r, g, b in pixels:
            f.write(f"{r} {g} {b}\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="根据中文/英文提示词生成一张程序化图片（PPM格式）")
    parser.add_argument("prompt", help="图片提示词，例如：'夕阳下的海边'。")
    parser.add_argument("-W", "--width", type=int, default=512, help="图片宽度，默认 512")
    parser.add_argument("-H", "--height", type=int, default=512, help="图片高度，默认 512")
    parser.add_argument("-o", "--output", default="output.ppm", help="输出文件路径，默认 output.ppm")
    args = parser.parse_args()

    if args.width <= 0 or args.height <= 0:
        raise SystemExit("宽度和高度必须为正整数")

    out_path = Path(args.output)
    pixels = generate_pixels(args.width, args.height, args.prompt)
    write_ppm(out_path, args.width, args.height, pixels)
    print(f"已生成图片: {out_path.resolve()}")


if __name__ == "__main__":
    main()
