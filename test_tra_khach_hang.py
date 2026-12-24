from tra_khach_hang import find_phone, priority_orders


def test_find_phone_empty_list():
    assert find_phone([], "0901112233") is None


def test_find_phone_outside_boundaries():
    phones = ["0901112233", "0912345678", "0938765432", "0977001122"]
    assert find_phone(phones, "0800000000") is None
    assert find_phone(phones, "0988888888") is None


def test_find_phone_first_and_last():
    phones = ["0901112233", "0912345678", "0938765432", "0977001122"]
    assert find_phone(phones, "0901112233") == 0
    assert find_phone(phones, "0977001122") == 3


def test_priority_orders_expected_order():
    vip = ["0901112233", "0912345678", "0938765432", "0977001122"]
    orders = [
        ("GH10021", "0901112233"),
        ("GH10047", "0988888888"),
        ("GH10052", "0977001122"),
        ("GH10088", "0912345678"),
        ("GH10113", "0800000000"),
    ]
    assert priority_orders(orders, vip) == ["GH10021", "GH10052", "GH10088"]


def test_priority_orders_empty_vip_list():
    orders = [("GH10021", "0901112233")]
    assert priority_orders(orders, []) == []
