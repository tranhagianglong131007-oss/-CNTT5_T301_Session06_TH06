"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def handle_recent(prices):
    raw_k = input("Số phiên: ").strip()
    if not raw_k.isdigit() or int(raw_k) <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")

    k = int(raw_k)
    recent, avg = recent_average(prices, k)
    if not recent:
        print("Chưa có dữ liệu giá.")
        return

    print(", ".join(money(p) for p in recent))
    print(f"Trung bình {len(recent)} phiên: {money(avg)}")


def handle_best_trade(prices):
    result = best_trade(prices)
    if result is None:
        print("Không có cách mua bán nào có lãi.")
    else:
        buy_day, sell_day, profit = result
        print(f"Mua phiên {buy_day}, bán phiên {sell_day}: lãi {money(profit)} mỗi cổ phiếu.")


def handle_benchmark():
    rows = benchmark(SIZES)
    print("n | best_trade (ms) | getsizeof list giá (byte)")
    prev_ms = None
    for n, ms, size_bytes in rows:
        if prev_ms is None:
            ms_text = f"{ms:.2f}"
        else:
            ratio = ms / prev_ms if prev_ms > 0 else 0.0
            ms_text = f"{ms:.2f} (x{ratio:.1f})"
        print(f"{n} | {ms_text} | {size_bytes}")
        prev_ms = ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            match choice:
                case "1":
                    text = input("Giá đóng cửa (đồng): ")
                    total = add_price(prices, text)
                    print(f"Đã thêm phiên {total}.")
                case "2":
                    handle_recent(prices)
                case "3":
                    handle_best_trade(prices)
                case "4":
                    handle_benchmark()
                case "5":
                    print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()