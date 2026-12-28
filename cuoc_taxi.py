"""Tính cước taxi Vinasun theo bậc quãng đường: tra bậc bằng bisect, cước lũy tiến theo từng bậc."""
from bisect import bisect_left

LIMITS = [10, 100, 300]  # ngưỡng bậc theo đơn vị 0,1 km: đến 1 km, đến 10 km, đến 30 km, trên 30 km
RATES = {"4": [12000, 15800, 13600, 11000], "7": [13000, 17600, 15000, 12400]}  # đồng/km mỗi bậc
NAMES = {"4": "xe 4 chỗ", "7": "xe 7 chỗ"}


def money(value):
    """Có sẵn. 188200 -> "188.200đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def show_km(tenths):
    """Có sẵn. 125 -> "12.5 km"."""
    return "%d.%d km" % (tenths // 10, tenths % 10)


def check_car(text):
    """Loại xe "4" hoặc "7"; trả chuỗi đã bỏ khoảng trắng."""
    clean_car = text.strip()
    if clean_car not in ("4", "7"):
        raise ValueError("Loại xe phải là 4 hoặc 7")
    return clean_car


def parse_km(text):
    """Đọc quãng đường "12.5" (tối đa một chữ số thập phân, 0.1 đến 999.9); trả số nguyên theo đơn vị 0,1 km."""
    clean_text = text.strip()
    err_msg = "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"
    if "." in clean_text:
        parts = clean_text.split(".")
        if len(parts) != 2:
            raise ValueError(err_msg)
        int_part, frac_part = parts
        if (
            not int_part
            or len(frac_part) != 1
            or not int_part.isascii()
            or not int_part.isdigit()
            or not frac_part.isascii()
            or not frac_part.isdigit()
        ):
            raise ValueError(err_msg)
        tenths = int(int_part) * 10 + int(frac_part)
    else:
        if not clean_text or not clean_text.isascii() or not clean_text.isdigit():
            raise ValueError(err_msg)
        tenths = int(clean_text) * 10

    if tenths < 1 or tenths > 9999:
        raise ValueError(err_msg)
    return tenths


def tier_of(tenths):
    """Bậc (0 đến 3) của quãng đường; ngưỡng thuộc bậc dưới ("đến 10 km" gồm 10 km). Dùng bisect, không if."""
    return bisect_left(LIMITS, tenths)


def fare(car, tenths):
    """Cước lũy tiến (đồng): mỗi bậc tính phần quãng đường nằm trong bậc đó nhân đơn giá của bậc."""
    rates = RATES[car]
    total_fare = 0
    low = 0
    num_limits = len(LIMITS)

    for tier_idx, rate in enumerate(rates):
        if tenths <= low:
            break
        upper = LIMITS[tier_idx] if tier_idx < num_limits else tenths
        segment = min(tenths, upper) - low
        total_fare += segment * rate // 10
        low = upper

    return total_fare


def many_trips(car, text):
    """Đọc "12.5; 0.8; 31" (bỏ phần rỗng); trả list (quãng đường, bậc, cước). Sai một chuyến thì báo "Chuyến thứ <k>: <lỗi>"."""
    raw_items = [item.strip() for item in text.split(";") if item.strip()]
    if not raw_items:
        raise ValueError("Chưa nhập chuyến nào")

    trips = []
    for trip_index, item in enumerate(raw_items, 1):
        try:
            tenths = parse_km(item)
        except ValueError as error:
            raise ValueError(f"Chuyến thứ {trip_index}: {error}")
        trips.append((tenths, tier_of(tenths), fare(car, tenths)))

    return trips
