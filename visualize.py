import matplotlib.pyplot as plt
import numpy as np

from svd_utils import count_values, load_image, relative_errors, singular_values


def main():
    rgb, output = load_image()
    m, n, _ = rgb.shape
    ranks = np.arange(1, min(m, n) + 1)
    spectra = singular_values(rgb)
    errors = relative_errors(spectra)[1:]
    ratio = count_values(m, n, ranks) / rgb.size

    fig, axes = plt.subplots(2, 2, figsize=(10, 7), layout="constrained")
    spectrum, energy, error, storage = axes.flat
    for values, label, color in zip(spectra, "RGB", ["#c64635", "#168456", "#285eb8"]):
        positive = values > 0
        spectrum.semilogy(ranks[positive], values[positive], label=label, color=color)
    spectrum.legend()
    spectrum.set(xlabel="Thứ tự i", ylabel="Giá trị kỳ dị (thang log)")

    energy.plot(ranks, 100 * (1 - errors**2), color="#168456")
    energy.set(xlabel="k", ylabel="Năng lượng giữ lại (%)")
    error.plot(ranks, 100 * errors, color="#285eb8")
    error.set(xlabel="k", ylabel="Sai số tương đối (%)")
    storage.plot(100 * ratio, 100 * errors, color="#a3481f")
    storage.set(xlabel="Số giá trị SVD so với RGB gốc (%)", ylabel="Sai số tương đối (%)")
    for axis in axes.flat:
        axis.grid(alpha=0.2)
    path = output / "curves.png"
    fig.savefig(path, dpi=160)
    plt.close(fig)
    print(path)


if __name__ == "__main__":
    main()
