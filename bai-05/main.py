"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def _view_recent_statement(txs):
    """Chức năng 1: Nhập k và in k giao dịch mới nhất trước."""
    raw_k = input("Số giao dịch: ").strip()
    try:
        k = int(raw_k)
    except ValueError:
        print("Lỗi: Số giao dịch phải là số nguyên dương")
        return

    if k <= 0:
        print("Lỗi: Số giao dịch phải là số nguyên dương")
        return

    for code, content, amount in latest_first(txs, k):
        print(f"{code} | {content} | {money(amount)}")


def _record_transaction(txs):
    """Chức năng 2: Nhập nội dung và số tiền để ghi giao dịch mới."""
    content = input("Nội dung: ")
    amount_text = input("Số tiền (âm là tiền ra): ")
    try:
        recorded = add_tx(txs, content, amount_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    print(f"Đã ghi {recorded[0]}: {money(recorded[2])}.")


def _observe_capacity():
    """Chức năng 3: Nhập n (1-100) và in các mốc đổi dung lượng list."""
    raw_n = input("Số phần tử (1-100): ").strip()
    try:
        n = int(raw_n)
    except ValueError:
        print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
        return

    if n < 1 or n > 100:
        print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
        return

    print("số phần tử | getsizeof (byte)")
    for count, size_bytes in capacity_steps(n):
        print(f"{count} | {size_bytes}")


def _run_benchmark():
    """Chức năng 4: Đo thời gian chạy statement_slow và latest_first."""
    print("n | insert(0) (ms) | đọc từ cuối (ms)")
    for n, slow_ms, fast_ms in benchmark(SIZES, number=3):
        print(f"{n} | {slow_ms:.2f} | {fast_ms:.2f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            _view_recent_statement(txs)
        elif choice == "2":
            _record_transaction(txs)
        elif choice == "3":
            _observe_capacity()
        elif choice == "4":
            _run_benchmark()
        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng MB Bank!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()