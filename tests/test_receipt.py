from shop.receipt import format_yen


def test_format_yen_groups_thousands():
    assert format_yen(1234567) == "¥1,234,567"


def test_format_yen_of_zero():
    assert format_yen(0) == "¥0"


def test_format_yen_of_a_negative_amount():
    assert format_yen(-1500) == "-¥1,500"
