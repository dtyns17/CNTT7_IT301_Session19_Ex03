# CNTT7_IT301_Session19_Ex03

## Bài tập: Tìm kiếm nhị phân – Tra cứu khách hàng VIP

### Nội dung
- Sửa cận phải của tìm kiếm nhị phân thành `len(phones) - 1`.
- Kiểm tra kết quả bằng `is not None` để không bỏ sót phần tử ở vị trí `0`.
- Giữ nguyên thứ tự đơn hàng khi lọc các đơn của khách hàng VIP.

### Chạy chương trình
```bash
python tra_khach_hang.py
```

### Chạy kiểm thử
Cài pytest nếu máy chưa có:
```bash
python -m pip install pytest
```
Sau đó chạy:
```bash
python -m pytest -q
```

Chi tiết truy vết lỗi và phân tích độ phức tạp nằm trong `PHAN_TICH.md`.
