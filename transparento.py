#!/usr/bin/env python3
####################################################################
# to run: python3 transparento.py
# This runs in a directory and scans all images in the directory and makes the background transparent
# Developoed by: Abhisek Mondal, UCSF, SF, CA
# Tested only on Line diagrams
#######################################################################
import os
import numpy as np
from PIL import Image

INPUT_DIR = "."
WHITE_THRESHOLD = 248
SUPPORTED_EXT = (".tif", ".tiff", ".png", ".jpg", ".jpeg")

def make_transparent(path):
    img = Image.open(path).convert("RGBA")

    # IMPORTANT: make writable copy
    data = np.array(img, copy=True)

    white_mask = (
        (data[..., 0] > WHITE_THRESHOLD) &
        (data[..., 1] > WHITE_THRESHOLD) &
        (data[..., 2] > WHITE_THRESHOLD)
    )

    data[..., 3][white_mask] = 0

    out = Image.fromarray(data, "RGBA")

    base, ext = os.path.splitext(path)
    out_path = f"{base}_transparent{ext}"

    if ext.lower() in (".tif", ".tiff"):
        out.save(out_path, compression=None)
    else:
        out.save(out_path)

    print(f"✔ {out_path}")

def main():
    for fname in os.listdir(INPUT_DIR):
        if fname.lower().endswith(SUPPORTED_EXT):
            if "_transparent" in fname:
                continue
            make_transparent(os.path.join(INPUT_DIR, fname))

if __name__ == "__main__":
    main()
