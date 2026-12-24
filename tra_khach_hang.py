def find_phone(phones, phone):
    # Tìm nhị phân trong danh sách số điện thoại đã sắp xếp tăng dần.
    # Trả về chỉ số nếu tìm thấy, ngược lại trả về None.
    lo = 0
    hi = len(phones) - 1

    while lo <= hi:
        mid = (lo + hi) // 2

        if phones[mid] == phone:
            return mid
        elif phones[mid] < phone:
            lo = mid + 1
        else:
            hi = mid - 1

    return None


def priority_orders(orders, vip_phones):
    # Giữ nguyên thứ tự đơn hàng ban đầu; chỉ lấy đơn của khách VIP.
    result = []
    for code, phone in orders:
        if find_phone(vip_phones, phone) is not None:
            result.append(code)
    return result


if __name__ == "__main__":
    vip = ["0901112233", "0912345678", "0938765432", "0977001122"]
    orders = [("GH10021", "0901112233"), ("GH10047", "0988888888"), ("GH10052", "0977001122"),
              ("GH10088", "0912345678"), ("GH10113", "0800000000")]
    print("Đơn ưu tiên:", priority_orders(orders, vip))
    print("Tra 0999999999:", find_phone(vip, "0999999999"))
    print("Ngày chưa có khách VIP:", priority_orders(orders, []))
