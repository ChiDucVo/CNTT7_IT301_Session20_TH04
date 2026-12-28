"""Chương trình menu dòng lệnh tính cước taxi Vinasun. Chạy: python main.py"""
from cuoc_taxi import LIMITS, RATES, NAMES, money, show_km, check_car, parse_km, tier_of, fare, many_trips


def show_menu(car):
    """Có sẵn. In menu chính kèm loại xe đang chọn."""
    print()
    print("===== VINASUN - TÍNH CƯỚC (%s) =====" % NAMES[car].upper())
    print("1. Xem bảng cước")
    print("2. Chọn loại xe")
    print("3. Tính cước một chuyến")
    print("4. Tính cước nhiều chuyến")
    print("5. Thoát")


def show_table(car):
    """Có sẵn. In bảng cước của loại xe car."""
    lows = [0] + LIMITS
    for k, rate in enumerate(RATES[car]):
        to = "đến " + show_km(LIMITS[k]) if k < len(LIMITS) else "trên " + show_km(lows[k])
        print("Bậc %d (%s): %s/km" % (k + 1, to, money(rate)))


def main():
    """Vòng lặp menu; bắt đầu với xe 4 chỗ; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    car = "4"

    while True:
        show_menu(car)
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_table(car)

        elif choice == "2":
            print("1. Xe 4 chỗ  2. Xe 7 chỗ")
            car_input = input("Chọn loại xe (4/7): ")
            try:
                car = check_car(car_input)
                print(f"Đang tính cho {NAMES[car]}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            km_input = input("Quãng đường (km): ")
            try:
                tenths = parse_km(km_input)
                tier = tier_of(tenths)
                trip_fare = fare(car, tenths)
                print(f"{show_km(tenths)} | bậc {tier + 1} | {money(trip_fare)}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            trips_input = input("Nhập các quãng đường (cách nhau bằng ';'): ")
            try:
                trip_rows = many_trips(car, trips_input)
                total_fare = 0
                for tenths, tier, trip_fare in trip_rows:
                    print(f"{show_km(tenths)} | bậc {tier + 1} | {money(trip_fare)}")
                    total_fare += trip_fare
                print(f"Tổng {len(trip_rows)} chuyến: {money(total_fare)}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
