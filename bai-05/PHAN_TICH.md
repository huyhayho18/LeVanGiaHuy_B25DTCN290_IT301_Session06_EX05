# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Chức năng 1 — Xem sao kê gần nhất | `k` (chuỗi từ `input()`, ép sang `int` dương) | Mỗi dòng `<mã> \| <nội dung> \| <+/-tiền>`, mới nhất trước | - `k` lớn hơn số giao dịch: in tất cả giao dịch hiện có<br>- Lịch sử rỗng hoặc `k <= 0`: không in dòng giao dịch nào (hoặc báo lỗi nếu `k` sai định dạng) |
| Chức năng 2 — Ghi giao dịch | `content: str`, `amount_text: str` (số nguyên khác `0`, có thể có `+` hoặc `-`) | `Đã ghi <mã>: <+/-tiền>.` và nối giao dịch vào cuối `txs` | - Nội dung rỗng/chỉ có khoảng trắng: `Lỗi: Nội dung không được để trống`<br>- Số tiền `0`, `-0`, `1.5`, chữ, chỉ có dấu `+`/`-`: `Lỗi: Số tiền phải là số nguyên khác 0 (âm là tiền ra)` |
| Chức năng 3 — Quan sát dung lượng list | `n` (số nguyên từ `1` đến `100`) | Bảng `số phần tử \| getsizeof (byte)` tại điểm khởi đầu và các mốc đổi dung lượng | - `n` ngoài `1..100` hoặc không phải số nguyên: `Lỗi: Số phần tử phải là số nguyên từ 1 đến 100` |
| Chức năng 4 — Đo bản cũ và bản mới | Các kích thước `n = 20000, 40000, 80000` | Bảng `n \| insert(0) (ms) \| đọc từ cuối (ms)` | - Không làm thay đổi lịch sử `txs`, chạy hoàn tất cả 3 kích thước |
| Chức năng 5 — Thoát | Lựa chọn `"5"` | `Cảm ơn quý khách đã sử dụng MB Bank!` và thoát chương trình | - Nhập sai menu (khác `1..5`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách `txs = make_txs()` và chạy vòng lặp `while True` trong `main()`.
2. Gọi `show_menu()` để in menu chính và đọc lựa chọn của người dùng.
3. Khi chọn `1`: đọc `k`, gọi `latest_first(txs, k)` và in từng dòng theo định dạng `<mã> | <nội dung> | <+/-tiền>`.
4. Khi chọn `2`: đọc nội dung và số tiền, gọi `add_tx(txs, content, amount_text)` trong khối `try/except ValueError` để nếu lỗi thì in `Lỗi: <thông báo>` mà vẫn giữ nguyên `txs`.
5. Khi chọn `3`: kiểm tra `n` trong `1..100`, gọi `capacity_steps(n)` và in các mốc đổi dung lượng.
6. Khi chọn `4`: gọi `benchmark(SIZES, number=3)` và in bảng thời gian của hai cách.
7. Khi chọn `5`: in thông báo cảm ơn và thoát khỏi vòng lặp menu.

## 3. insert(0) và đọc từ cuối

- **Số phần tử bị dịch khi `statement_slow` dựng sao kê `n` giao dịch:** Khi chèn phần tử thứ `m` (`0`-based) vào vị trí `0` của list kết quả đang có `m` phần tử, toàn bộ `m` phần tử hiện có phải dịch sang phải 1 ô. Tổng số phần tử bị dịch qua `n` giao dịch là:
  $$0 + 1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2}$$
- **Big-O hai cách:**
  - `statement_slow` (`insert(0)` mỗi bước): thời gian **O(n^2)**, bộ nhớ phụ **$O(n)$** cho list kết quả.
  - `latest_first` (đọc ngược từ cuối và `append`): thời gian **$O(k)$** (tối đa **O(n)** khi lấy toàn bộ `n` giao dịch), bộ nhớ phụ **O(k)** (tối đa **$O(n)$**).

Phiên bản Python, máy đo: Python 3.10.16, Linux x86_64 (`benchmark((20000, 40000, 80000), number=3)`).

| n | insert(0) (ms) | Đọc từ cuối (ms) |
|---|---|---|
| 20.000 | `236.41` | `9.97` |
| 40.000 | `905.35` | `27.93` |
| 80.000 | `3802.22` | `50.46` |

- Khi `n` gấp đôi (`20.000 -> 40.000 -> 80.000`): bản dùng `insert(0)` tăng khoảng **3.8–4.2 lần** mỗi lần gấp đôi `n` (đúng tính chất bậc hai O(n^2)), trong khi bản đọc từ cuối + `append` chỉ tăng khoảng **1.8–2.8 lần** (tăng tuyến tính O(n)).

## 4. Mốc dung lượng list (n = 40)

Số đo thực tế trên Python 3.10.16 (Linux x86_64) với `capacity_steps(40)`:

| Số phần tử | getsizeof (byte) | Tăng thêm |
|---|---|---|
| `0` | `56` | — |
| `1` | `88` | `+32` byte |
| `5` | `120` | `+32` byte |
| `9` | `184` | `+64` byte |
| `17` | `248` | `+64` byte |
| `25` | `312` | `+64` byte |
| `33` | `376` | `+64` byte |

Vì sao append tính trung bình vẫn nhanh:
CPython cấp phát dư sẵn một số ô trống trong mảng con trỏ bên dưới list theo từng nấc tăng trưởng. Đa số các lần gọi `append()` chỉ ghi thẳng con trỏ vào ô trống tiếp theo trong thời gian $O(1)$; chỉ ở một số ít lần đầy vùng nhớ mới cần cấp phát vùng lớn hơn và sao chép các phần tử hiện có ($O(m)$). Chia đều chi phí chép lại đó cho các lần `append` thành công xen giữa, mỗi thao tác `append` tốn **$O(1)$ thời gian khấu hao (amortized $O(1)$)**
