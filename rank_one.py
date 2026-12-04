import matplotlib.pyplot as plt
import numpy as np

from svd_utils import check_rank, decompose, load_image, reconstruct, to_pixels

COMPONENTS = [1, 2, 5, 20]
CHANNEL = "B"


def main():
    rgb, output = load_image()
    if CHANNEL not in ("R", "G", "B") or not COMPONENTS:
        raise SystemExit("Chọn kênh R, G hoặc B và ít nhất một thành phần.")
    for k in COMPONENTS:
        check_rank(k, min(rgb.shape[:2]))

    factors = decompose(rgb)
    U, s, Vt = factors["RGB".index(CHANNEL)]
    fig, axes = plt.subplots(2, len(COMPONENTS), squeeze=False,
                             figsize=(3 * len(COMPONENTS), 6), layout="constrained")
    for column, k in enumerate(COMPONENTS):
        i = k - 1
        layer = s[i] * np.outer(U[:, i], Vt[i, :])
        limit = np.max(np.abs(layer)) or 1
        top, bottom = axes[:, column]
        top.imshow(layer, cmap="RdBu_r", vmin=-limit, vmax=limit)
        top.set_title(f"Kênh {CHANNEL}, lớp {k}")
        bottom.imshow(to_pixels(reconstruct(factors, k)))
        bottom.set_title(f"RGB, giữ {k} lớp mỗi kênh")
        top.axis("off")
        bottom.axis("off")
    path = output / f"components_{CHANNEL}.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(path)


if __name__ == "__main__":
    main()
