# PHÂN TÍCH BÀI 03 – TÌM KIẾM NHỊ PHÂN

## 1. Truy vết lỗi `find_phone(vip, "0988888888")` ở mã cũ

Danh sách VIP có 4 phần tử, chỉ số hợp lệ là `0..3`. Mã cũ khởi tạo `hi = len(phones)`, tức `hi = 4`.

| Vòng | `lo` | `hi` | `mid = (lo + hi) // 2` | Truy cập / kết quả | Cập nhật |
|---|---:|---:|---:|---|---|
| 1 | 0 | 4 | 2 | `phones[2] = "0938765432" < "0988888888"` | `lo = 3` |
| 2 | 3 | 4 | 3 | `phones[3] = "0977001122" < "0988888888"` | `lo = 4` |
| 3 | 4 | 4 | 4 | Truy cập `phones[4]` gây `IndexError` | Không thực hiện được |

Dòng trực tiếp gây lỗi là `if phones[mid] == phone:` vì `mid` bằng `4`, vượt chỉ số cuối hợp lệ là `3`.

Lỗi bắt đầu ở vòng 3: sau vòng 2, `lo = 4`, nên `mid = 4` không còn là chỉ số hợp lệ.

Khi tìm một số có trong danh sách, thuật toán có thể gặp đúng phần tử và `return` trước khi phạm vi tìm kiếm đi ra ngoài danh sách. Vì vậy một số lần tìm thành công vẫn có thể che giấu lỗi khởi tạo `hi`.

## 2. Vì sao danh sách rỗng cũng lỗi?

Với `find_phone([], "0901112233")` ở mã cũ:
- `lo = 0`, `hi = len([]) = 0`.
- Điều kiện `lo <= hi` đúng.
- `mid = 0`, sau đó chương trình truy cập `phones[0]`.
- Danh sách rỗng không có chỉ số `0`, nên phát sinh `IndexError`.

Nếu khởi tạo đúng `hi = len(phones) - 1`, danh sách rỗng có `hi = -1`; điều kiện `lo <= hi` sai ngay từ đầu và hàm trả `None`.

## 3. Lỗi bỏ sót khách VIP ở vị trí đầu

Sau khi chỉ sửa `hi`, nhưng vẫn giữ điều kiện `if find_phone(vip_phones, phone):`, kết quả sẽ là:

```text
Đơn ưu tiên: ['GH10052', 'GH10088']
```

Đơn bị thiếu là `GH10021`, có số điện thoại `0901112233` ở vị trí `0`.

`find_phone` trả về số nguyên `0` khi tìm thấy phần tử đầu tiên. Trong Python, `0` được xem là giá trị sai (`False`) trong điều kiện `if`, nên đơn này không được thêm vào kết quả.

Điều kiện đúng là:

```python
if find_phone(vip_phones, phone) is not None:
```

Không dùng `if find_phone(...) >= 0` vì khi không tìm thấy, hàm trả `None`; phép so sánh `None >= 0` gây `TypeError`.

## 4. Độ phức tạp thời gian

Gọi `m` là số đơn hàng và `n` là số số điện thoại VIP:
- Mỗi lần tìm nhị phân tốn `O(log n)` trong trường hợp xấu nhất.
- Duyệt `m` đơn, tổng thời gian là **`O(m log n)`** (với danh sách rỗng, mỗi lần tìm kết thúc ngay).
- Nếu tìm tuần tự từng số điện thoại trong danh sách VIP cho mỗi đơn, tổng thời gian có thể là **`O(mn)`**.

Tìm kiếm nhị phân hiệu quả khi danh sách VIP đã được sắp xếp. Danh sách kết quả cần thêm tối đa `O(m)` bộ nhớ.

## 5. Năm bộ dữ liệu kiểm thử biên

Dùng danh sách VIP:

```python
vip = ["0901112233", "0912345678", "0938765432", "0977001122"]
```

| Trường hợp | Dữ liệu tìm kiếm | Kết quả mong đợi |
|---|---|---|
| List VIP rỗng | `find_phone([], "0901112233")` | `None` |
| Nhỏ hơn mọi số VIP | `find_phone(vip, "0800000000")` | `None` |
| Lớn hơn mọi số VIP | `find_phone(vip, "0988888888")` | `None` |
| Phần tử đầu (vị trí 0) | `find_phone(vip, "0901112233")` | `0` |
| Phần tử cuối | `find_phone(vip, "0977001122")` | `3` |

Các trường hợp trên được kiểm tra trong `test_tra_khach_hang.py`.

## 6. Kết quả sau khi sửa

```text
Đơn ưu tiên: ['GH10021', 'GH10052', 'GH10088']
Tra 0999999999: None
Ngày chưa có khách VIP: []
```

Hai thay đổi cốt lõi:
1. Đổi `hi = len(phones)` thành `hi = len(phones) - 1` để `hi` luôn là chỉ số cuối hợp lệ.
2. Đổi điều kiện kiểm tra kết quả thành `is not None` để vị trí `0` vẫn được nhận diện là tìm thấy.
