# Một bức ảnh cần bao nhiêu con số?

Thực nghiệm đi kèm chuyên san **MATHVERSE** về phân rã giá trị kỳ dị (Singular Value Decomposition, SVD).

Ảnh thác nước có 256 × 256 pixel, tương ứng với 196.608 giá trị RGB. Nếu chỉ giữ 20 thành phần SVD trên mỗi kênh màu, ta có thể dựng lại ảnh từ 30.780 giá trị. Hãy nhìn phần bọt nước dưới chân thác khi số thành phần tăng dần.

| Ảnh gốc | k = 5 | k = 20 | k = 50 |
|:---:|:---:|:---:|:---:|
| ![Thác nước](images/waterfall.png) | ![Giữ 5 thành phần](examples/k_5.png) | ![Giữ 20 thành phần](examples/k_20.png) | ![Giữ 50 thành phần](examples/k_50.png) |

## Chạy thử

1. Cài [Python](https://www.python.org/downloads/). Nhóm đã thử với Python 3.12.
2. Chọn **Code → Download ZIP**, giải nén và mở thư mục chứa `README.md`.
3. Mở terminal trong thư mục đó. Trên Windows, bạn có thể gõ `cmd` vào thanh địa chỉ của File Explorer rồi nhấn Enter.
4. Chạy lần lượt hai lệnh sau.

```bash
python -m pip install -r requirements.txt
python reconstruct.py
```

Mở [thư mục dự án](.) trên máy và tìm `results/waterfall/k_20.png`. Ảnh này được dựng với 20 thành phần trên mỗi kênh. Để thử mức khác, sửa `K = 20` ở đầu `reconstruct.py`, lưu rồi chạy lại lệnh thứ hai.

Nếu máy dùng `py` hoặc `python3`, hãy thay `python` trong tất cả các lệnh bằng tên tương ứng.

## Dùng ảnh của bạn

Đặt ảnh PNG hoặc JPG vào thư mục `images`. Mở [svd_utils.py](svd_utils.py), đổi dòng `IMAGE_PATH` thành tên ảnh của bạn rồi lưu. Ví dụ

```python
IMAGE_PATH = "images/anh cua toi.jpg"
```

Cả năm chương trình đều đọc đường dẫn này. Kết quả nằm trong `results/anh cua toi/`. Khi chạy lại cùng cấu hình, chương trình cập nhật tệp kết quả cùng tên.

Có thể dùng ảnh chữ nhật. Chọn $k$ nguyên từ 1 đến độ dài cạnh ngắn tính bằng pixel. Nếu ảnh nhỏ, hãy điều chỉnh cả `K_VALUES` và `COMPONENTS`. Với ảnh chụp độ phân giải cao, nên thử trước trên một bản thu nhỏ vì tính SVD toàn ảnh có thể tốn nhiều bộ nhớ. Chương trình xử lý ba kênh RGB 8 bit. Với ảnh trong suốt, hãy ghép nền trước khi chạy.

## Các thí nghiệm

| Lệnh | Tham số ở đầu tệp | Kết quả |
|---|---|---|
| `python reconstruct.py` | `K = 20` | Ảnh tái tạo `k_20.png` |
| `python calculate_error.py` | `K_VALUES = [5, 20, 50]` | In bảng số liệu và lưu `metrics.csv` để mở trong Google Sheets |
| `python find_k.py` | `TARGET_ERROR = 0.10` | Tìm số thành phần nhỏ nhất đạt ngưỡng sai số 10% và lưu ảnh |
| `python visualize.py` | Tự xét mọi mức $k$ | Bốn biểu đồ trong `curves.png` |
| `python rank_one.py` | `CHANNEL = "B"`, `COMPONENTS = [1, 2, 5, 20]` | Các lớp riêng và ảnh cộng dồn trong `components_B.png` |

## Đọc kết quả

Với mỗi kênh màu $C$, ta giữ $k$ giá trị kỳ dị lớn nhất cùng các vectơ tương ứng.

$$A_{C,k}=\sum_{i=1}^k\sigma_{C,i}u_{C,i}v_{C,i}^{T}.$$

Theo định lý Eckart–Young, đây là một xấp xỉ có sai số Frobenius nhỏ nhất trong các ma trận hạng không quá $k$ của kênh đó. Gộp ba kênh, sai số tương đối là

$$\varepsilon_k=\sqrt{\frac{\sum_C\lVert A_C-A_{C,k}\rVert_F^2}{\sum_C\lVert A_C\rVert_F^2}}=\sqrt{\frac{\sum_C\sum_{i>k}\sigma_{C,i}^2}{\sum_C\sum_i\sigma_{C,i}^2}}.$$

Vì vậy, `calculate_error.py` chỉ cần các giá trị kỳ dị. Sai số được tính trước khi giới hạn màu và làm tròn để ghi PNG. Với ảnh đen hoàn toàn, mẫu số bằng 0 nên sai số tương đối không xác định.

| k mỗi kênh | Sai số | Năng lượng giữ lại | Số giá trị SVD | Tỉ lệ so với RGB gốc |
|---:|---:|---:|---:|---:|
| 5 | 25,22% | 93,64% | 7.695 | 3,91% |
| 20 | 15,39% | 97,63% | 30.780 | 15,66% |
| 50 | 8,54% | 99,27% | 76.950 | 39,14% |

Năng lượng giữ lại bằng $1-\varepsilon_k^2$. Với ảnh mẫu, sai số giảm từ 10,0635% ở $k=41$ xuống 9,8783% ở $k=42$. Vì vậy **42 là mức nhỏ nhất để sai số không vượt quá 10%** khi dùng chung $k$ cho ba kênh.

Với ảnh $m\times n$, các hệ số SVD chiếm $3k(m+n+1)$ giá trị. Dung lượng còn phụ thuộc vào số byte cho mỗi giá trị. Các tệp PNG xuất ra chứa ảnh đã dựng đủ kích thước và sử dụng cách nén riêng.

![Phổ giá trị kỳ dị, năng lượng, sai số và số giá trị cần lưu](examples/curves.png)

## Quan sát từng thành phần hạng một

Hàng trên biểu diễn từng lớp riêng của kênh lam. Màu đỏ chỉ phần được cộng thêm, xanh chỉ phần bị trừ đi và trắng ứng với giá trị gần 0. Mỗi lớp dùng thang màu riêng để dễ nhìn chi tiết. Hàng dưới là ảnh RGB khi cộng tất cả các lớp từ 1 đến vị trí đang xét trên mỗi kênh.

![Các lớp hạng một và ảnh tái tạo](examples/components_B.png)
