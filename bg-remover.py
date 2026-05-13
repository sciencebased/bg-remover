#!/usr/bin/env python3
import sys
from PIL import Image, ImageSequence
import numpy as np


def remove_green_chroma(frame, tolerance=80):
    rgba = frame.convert("RGBA")
    arr = np.array(rgba)
    r, g, b = arr[..., 0].astype(int), arr[..., 1].astype(int), arr[..., 2].astype(int)
    green_mask = (g > 100) & (g > r + tolerance // 2) & (g > b + tolerance // 2)
    arr[green_mask] = [0, 0, 0, 0]
    return Image.fromarray(arr, "RGBA")


def to_palette_with_transparency(rgba_frame):
    arr = np.array(rgba_frame)
    alpha = arr[..., 3]
    rgb = Image.fromarray(arr[..., :3], "RGB")
    pal = rgb.convert("P", palette=Image.ADAPTIVE, colors=255)
    pal_arr = np.array(pal)
    pal_arr[alpha == 0] = 255
    out = Image.fromarray(pal_arr, "P")
    out.putpalette(pal.getpalette() + [0, 0, 0] * (256 - len(pal.getpalette()) // 3))
    out.info["transparency"] = 255
    return out


def main():
    if len(sys.argv) != 3:
        print("Usage: bg-remover <input.gif> <output.gif>")
        sys.exit(1)

    src, dst = sys.argv[1], sys.argv[2]
    gif = Image.open(src)
    durations = []
    frames = []
    for frame in ImageSequence.Iterator(gif):
        durations.append(frame.info.get("duration", 100))
        cleaned = remove_green_chroma(frame)
        frames.append(to_palette_with_transparency(cleaned))

    frames[0].save(
        dst,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=gif.info.get("loop", 0),
        disposal=2,
        transparency=255,
        optimize=False,
    )
    print(f"Saved {dst} ({len(frames)} frames)")


if __name__ == "__main__":
    main()
