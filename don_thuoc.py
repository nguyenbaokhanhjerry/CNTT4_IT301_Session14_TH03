"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""

def make_book():
    """Tạo sổ đơn thuốc mẫu."""
    book = {"orders": {}, "by_phone": {}, "next": 1}

    for phone, items in (
        ("0912345678", "PARA x2, VITC x1"),
        ("0987654321", "AMOX x1"),
        ("0912345678", "VITC x3")
    ):
        add_order(book, phone, items)

    return book


def parse_items(text):
    """Tách danh sách thuốc."""
    result = []
    seen = set()

    parts = text.split(",")

    for part in parts:
        part = part.strip()
        pieces = part.split("x")

        if len(pieces) != 2:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        code = pieces[0].strip().upper()
        quantity = pieces[1].strip()

        if len(code) < 2 or len(code) > 8 or not code.isalnum():
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        if not quantity.isdigit() or int(quantity) < 1 or int(quantity) > 10:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")

        seen.add(code)
        result.append((code, int(quantity)))

    return result


def add_order(book, phone_text, items_text):
    """Thêm đơn thuốc mới."""
    phone = phone_text.strip()

    if len(phone) != 10 or not phone.startswith("0") or not phone.isdigit():
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    items = parse_items(items_text)

    order_id = "DT" + str(book["next"]).zfill(4)

    book["orders"][order_id] = {
        "phone": phone,
        "items": items
    }

    if phone not in book["by_phone"]:
        book["by_phone"][phone] = []

    book["by_phone"][phone].append(order_id)
    book["next"] += 1

    return order_id


def orders_of(book, phone_text):
    """Tìm đơn theo số điện thoại."""
    phone = phone_text.strip()

    if len(phone) != 10 or not phone.isdigit():
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    if phone not in book["by_phone"]:
        raise ValueError(f"Khách {phone} chưa có đơn")

    return book["by_phone"][phone]


def top_medicine(book, phone_text):
    """Tìm thuốc được mua nhiều nhất."""
    order_ids = orders_of(book, phone_text)

    totals = {}

    for order_id in order_ids:
        for code, quantity in book["orders"][order_id]["items"]:
            if code not in totals:
                totals[code] = 0

            totals[code] += quantity

    best = None

    for code in totals:
        if best is None or totals[code] >= totals[best]:
            best = code

    return best, totals[best]


def cancel_order(book, order_text):
    """Hủy đơn thuốc."""
    order_id = order_text.strip().upper()

    if order_id not in book["orders"]:
        raise ValueError(f"Không có đơn {order_id}")

    phone = book["orders"][order_id]["phone"]

    del book["orders"][order_id]

    book["by_phone"][phone].remove(order_id)

    if len(book["by_phone"][phone]) == 0:
        del book["by_phone"][phone]

    return phone
