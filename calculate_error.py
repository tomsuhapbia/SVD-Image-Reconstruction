import csv

from svd_utils import check_rank, count_values, load_image, relative_errors, singular_values

K_VALUES = [5, 20, 50]


def main():
    rgb, output = load_image()
    m, n, _ = rgb.shape
    for k in K_VALUES:
        check_rank(k, min(m, n))

    spectra = singular_values(rgb)
    errors = relative_errors(spectra)
    path = output / "metrics.csv"
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["k", "error_pct", "energy_pct", "values", "values_pct"])
        for k in K_VALUES:
            error = errors[k]
            energy = 1 - error**2
            count = count_values(m, n, k)
            ratio = count / rgb.size
            writer.writerow([k, 100 * error, 100 * energy, count, 100 * ratio])
            print(f"k={k} | Sai số {error:.2%} | Năng lượng {energy:.2%} | "
                  f"{count} giá trị ({ratio:.2%})")
    print(path)


if __name__ == "__main__":
    main()
