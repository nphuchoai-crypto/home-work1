# Ghi chú học tập: Machine Learning & Deep Learning

> Mỗi buổi học thêm một mục: **Ngày - Chủ đề - Đã hiểu - Còn vướng - Bài thực hành**.

---

## Phần 1: Machine Learning

### 06/11/2026 - Hàm y = a·x + b và hàm `tim_a_b`

**Đã hiểu**
- `a` là độ dốc (weight), `b` là giá trị của `y` khi `x = 0` (bias).
- Từ hai điểm: `a = (y2 - y1) / (x2 - x1)`, `b = y1 - a * x1`. Nếu `x1 == x2` thì không tìm được `a`, `b`.
- Nhiều điểm có nhiễu thì cần tìm đường khớp nhất, gọi là hồi quy tuyến tính.
- Vòng lặp học: dự đoán ŷ → đo loss (MSE) → cập nhật `a`, `b` bằng gradient descent → lặp lại.

**Python rút ra**
- `x: float` là gợi ý kiểu, còn `x = float` là gán giá trị mặc định.
- Chỉ cần tính toán thì dùng hàm, không cần `class`. Trả về nhiều giá trị bằng tuple: `return a, b`.
- Kiểm tra đầu vào bằng `raise ValueError(...)`, bắt lỗi bằng `try / except ValueError as e:`.
- Trong `assert điều_kiện, "thông điệp"`, phần sau dấu phẩy là thông điệp, nên so sánh tuple phải có ngoặc: `assert f(...) == (3.0, -1.0)`.
- Phép `/` luôn trả về số thực. Số thực lẻ thì so sánh bằng `math.isclose(...)` thay vì `==`.
- `assert` thất bại thì kiểm tra cả hàm lẫn đáp án giải tay. Nên cố ý cho đáp án sai để xem test đỏ trước.

### Hàm loss MSE (`mse.py`)

**Đã hiểu**
- MSE = trung bình của bình phương sai số `(y_thật - y_dự_đoán)²`.
- Thử các `w` khác nhau (1, 1.5, 2) với dữ liệu `y = 2x` thì MSE nhỏ nhất (bằng 0) khi `w = 2`. Đây là ý tưởng "tìm w làm loss nhỏ nhất".

### Dự đoán giá nhà bằng scikit-learn (`house_price_simple.py`)

**Đã hiểu**
- Quy trình 7 bước: import → tạo dữ liệu (DataFrame) → tách `x` (đặc trưng) và `y` (đáp án) → `train_test_split` → `model.fit` → `model.predict` → vẽ biểu đồ.
- `x` dùng `df[["Size"]]` (2 chiều), `y` dùng `df["Price"]` (1 chiều).
- Giữ lại một phần dữ liệu (`test_size=0.2`) để kiểm tra mô hình trên dữ liệu chưa thấy.

**Còn vướng / cần làm tiếp**
- [ ] Đánh giá mô hình trên `x_test` (ví dụ tính MSE).
- [ ] Tự viết gradient descent cho y = a·x + b, rồi so với kết quả của `LinearRegression`.

### 07/12/2026 - Tự viết gradient descent cho y = w·x (`gia_nha.py`)

**Đã hiểu**
- Mô hình chỉ có `w` (chưa có `b`): `ŷ = w * x`.
- Gradient của MSE theo `w`: `dL/dw = -2/n * Σ xᵢ·(yᵢ - ŷᵢ)`. Đây là hàm `gradient(w)`.
- Cập nhật: `w = w - lr * g`. Gradient âm thì `w` tăng, gradient dương thì `w` giảm.
- `lr` phải nhỏ (`1e-5`) vì `x` lớn (150–250), gradient rất lớn. `lr` lớn quá thì `w` sẽ nhảy loạn.
- Kết quả 6 bước: `w` từ 0 → ~2.1358, `g` giảm dần về gần 0, loss giảm từ ~2084 về ~507.94 rồi đứng yên.
- Loss không về 0 vì dữ liệu không nằm đúng trên một đường `y = w·x` (thiếu `b`, có nhiễu).

**Python rút ra**
- `zip(a, b)` ghép từng cặp phần tử để duyệt song song hai list.
- List comprehension: `[w * xi for xi in x]` để tính dự đoán cho cả list.

**Còn vướng / cần làm tiếp**
- [ ] Thêm `b` vào mô hình (cần thêm gradient theo `b`).
- [ ] `gradient(w)` đang dùng biến toàn cục `x`, `y`; nên truyền vào làm tham số.

---

## Phần 2: Deep Learning

_(Chưa bắt đầu. Thêm mục mới khi học bài đầu tiên.)_

---

## Câu hỏi còn mở
- ...
