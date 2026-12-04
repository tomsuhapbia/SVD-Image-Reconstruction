from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageOps

IMAGE_PATH = "images/waterfall.png"
ROOT = Path(__file__).resolve().parent


def load_image():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    path = ROOT / IMAGE_PATH
    if not path.is_file():
        raise SystemExit(f"Không tìm thấy ảnh: {path}")
    with Image.open(path) as image:
        rgb = np.asarray(ImageOps.exif_transpose(image).convert("RGB")) / 255.0
    output = ROOT / "results" / path.stem
    output.mkdir(parents=True, exist_ok=True)
    return rgb, output


def decompose(rgb):
    return [np.linalg.svd(channel, full_matrices=False)
            for channel in np.moveaxis(rgb, -1, 0)]


def singular_values(rgb):
    return np.linalg.svd(np.moveaxis(rgb, -1, 0), compute_uv=False)


def check_rank(k, limit):
    if not isinstance(k, int) or not 1 <= k <= limit:
        raise SystemExit(f"k phải là số nguyên từ 1 đến {limit}.")


def reconstruct(factors, k):
    check_rank(k, len(factors[0][1]))
    layers = []
    for U, s, Vt in factors:
        layers.append((U[:, :k] * s[:k]) @ Vt[:k, :])
    return np.stack(layers, axis=-1)


def to_pixels(rgb):
    return np.rint(255 * np.clip(rgb, 0, 1)).astype(np.uint8)


def save_image(factors, k, output):
    path = output / f"k_{k}.png"
    Image.fromarray(to_pixels(reconstruct(factors, k))).save(path)
    print(path)


def relative_errors(spectra):
    power = np.sum(np.square(spectra), axis=0)
    tail = np.append(np.cumsum(power[::-1])[::-1], 0.0)
    if tail[0] == 0:
        raise SystemExit("Ảnh đen hoàn toàn nên sai số tương đối không xác định.")
    return np.sqrt(tail / tail[0])


def count_values(m, n, k):
    return 3 * k * (m + n + 1)
