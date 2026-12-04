import numpy as np

from svd_utils import count_values, decompose, load_image, relative_errors, save_image

TARGET_ERROR = 0.10


def main():
    if not 0 < TARGET_ERROR < 1:
        raise SystemExit("TARGET_ERROR phải nằm giữa 0 và 1.")

    rgb, output = load_image()
    factors = decompose(rgb)
    errors = relative_errors([s for _, s, _ in factors])
    k = int(np.flatnonzero(errors[1:] <= TARGET_ERROR)[0]) + 1
    m, n, _ = rgb.shape
    print(f"k nhỏ nhất: {k}")
    print(f"Sai số: {errors[k]:.4%}")
    print(f"Số giá trị: {count_values(m, n, k)} / {rgb.size}")
    save_image(factors, k, output)


if __name__ == "__main__":
    main()
