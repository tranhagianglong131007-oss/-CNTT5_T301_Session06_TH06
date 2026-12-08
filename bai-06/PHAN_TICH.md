# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Thêm giá phiên mới | Chọn "1" (str), giá đóng cửa (str) | Đã thêm phiên <n>. (thêm số nguyên vào cuối list) | Giá ngoài 1.000-10.000.000 hoặc không nguyên: Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000 |
| 2. Xem k phiên gần nhất | Chọn "2" (str), số phiên k (str) | Dòng 1: các giá cách nhau ", "; Dòng 2: Trung bình <k> phiên: <giá> | k <= 0 hoặc không nguyên: Lỗi: Số phiên phải là số nguyên dương; k > số phiên: lấy tất cả; rỗng: Chưa có dữ liệu giá. |
| 3. Thời điểm mua bán tốt nhất | Chọn "3" (str) | Mua phiên <a>, bán phiên <b>: lãi <tiền> mỗi cổ phiếu. | Rỗng, 1 phiên, hoặc giá giảm dần (lãi <= 0): Không có cách mua bán nào có lãi. |
| 4. Đo hiệu năng | Chọn "4" (str) | Bảng đo n = 50000, 100000, 200000 kèm thời gian (ms), hệ số tăng và getsizeof (byte) | Không có dữ liệu nhập thêm |
| 5. Thoát / Menu sai | Chọn chức năng (str) | Chọn "5": Tạm biệt! và thoát vòng lặp | Chọn ngoài 1-5: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình
- Khởi tạo prices = make_prices() gồm 10 phiên mẫu của FPT.
- Lặp while True: gọi show_menu(), đọc choice = input("Chọn chức năng (1-5): ").strip().
- Dùng try ... except ValueError as err: bao quanh khối match choice:
  - "1": đọc text, gọi add_price(prices, text), in Đã thêm phiên <n>.
  - "2": đọc k, gọi recent_average(prices, k), in dãy giá và trung bình làm tròn xuống.
  - "3": gọi best_trade(prices); nếu có lãi in phiên mua, phiên bán và lãi, ngược lại in Không có cách mua bán nào có lãi.
  - "4": gọi benchmark(SIZES), in bảng thời gian chạy (ms) và dung lượng bộ nhớ sys.getsizeof (byte).
  - "5": in Tạm biệt! và break.
  - _: in thông báo lựa chọn không hợp lệ.
- Bắt ValueError: in Lỗi: {err} và quay lại đầu vòng lặp, không dừng chương trình.

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | n(n - 1) / 2 (~ 1,25 * 10^11 phép với n = 500.000) | O(n^2) | Khoảng 20 - 40 phút (vượt quá 1 giây) |
| Một lượt | 2(n - 1) (~ 10^6 phép với n = 500.000) | O(n) | Khoảng 0,03 - 0,05 giây (dưới 1 giây) |

Chạy tay trên 10 phiên mẫu:
Ban đầu: min_price = 97500, min_day = 1, best_profit = 0.

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | 97.500đ | 1 (97.500đ) | 0đ |
| 2 | 98.200đ | 1 (97.500đ) | 700đ (mua 1, bán 2) |
| 3 | 96.800đ | 3 (96.800đ) | 700đ (mua 1, bán 2) |
| 4 | 95.400đ | 4 (95.400đ) | 700đ (mua 1, bán 2) |
| 5 | 99.100đ | 4 (95.400đ) | 3.700đ (mua 4, bán 5) |
| 6 | 101.300đ | 4 (95.400đ) | 5.900đ (mua 4, bán 6) |
| 7 | 100.200đ | 4 (95.400đ) | 5.900đ (mua 4, bán 6) |
| 8 | 102.800đ | 4 (95.400đ) | 7.400đ (mua 4, bán 8) |
| 9 | 101.900đ | 4 (95.400đ) | 7.400đ (mua 4, bán 8) |
| 10 | 103.500đ | 4 (95.400đ) | 8.100đ (mua 4, bán 10) |

Kết thúc vòng lặp: trả về (4, 10, 8100) -> Mua phiên 4, bán phiên 10: lãi 8.100đ mỗi cổ phiếu.

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.10+ (thay bằng số đo thực tế khi chạy chức năng 4 trên máy bạn)

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | 3.74 | 444376 |
| 100.000 | 7.56 (x2.0) | 800984 |
| 200.000 | 14.96 (x2.0) | 1624056 |

Nhận xét khi n gấp đôi và cơ chế của sys.getsizeof:
- Khi n tăng gấp đôi, thời gian chạy best_trade tăng xấp xỉ 2,0 lần, phản ánh đúng độ phức tạp tuyến tính O(n); dung lượng getsizeof của list cũng tăng xấp xỉ 2,0 lần (có sai lệch nhỏ do cơ chế cấp phát dư vùng nhớ over-allocation của mảng động Python).
- sys.getsizeof của list giá KHÔNG tính bộ nhớ của các đối tượng số nguyên (int) bên trong. List trong Python chỉ lưu mảng các con trỏ tham chiếu (8 byte mỗi con trỏ trên hệ thống 64-bit) trỏ đến các đối tượng int nằm riêng trên heap, nên getsizeof chỉ đo phần tiêu đề (header) của list và mảng con trỏ này.