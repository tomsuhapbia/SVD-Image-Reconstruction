from svd_utils import check_rank, decompose, load_image, save_image

K = 20


def main():
    rgb, output = load_image()
    check_rank(K, min(rgb.shape[:2]))
    save_image(decompose(rgb), K, output)


if __name__ == "__main__":
    main()
