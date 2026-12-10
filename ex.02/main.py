
"""Chương trình menu dòng lệnh tiết kiệm Techcombank."""

from tiet_kiem import (
    money,
    parse_money,
    parse_rate,
    balance_after,
    months_to_reach,
    yearly_table
)


def show_menu():
    """Hiển thị menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Xem số dư sau n tháng")
    print("3. Tính số tháng để đạt mục tiêu")
    print("4. Xem bảng số dư theo năm")
    print("5. Thoát chương trình")


def main():
    """Điều khiển chương trình."""

    principal = None
    rate_bp = None

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        # Chức năng 1: Nhập tiền gửi và lãi suất
        if choice == "1":
            try:
                amount_text = input("Nhập số tiền gửi: ")
                amount = parse_money(amount_text)

                rate_text = input("Nhập lãi suất (%/năm): ")
                rate = parse_rate(rate_text)

                principal = amount
                rate_bp = rate

                print(
                    f"Đã lưu: gửi {money(principal)}, "
                    f"lãi {rate_bp / 100:.2f}%/năm."
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 2: Tính số dư sau n tháng
        elif choice == "2":
            if principal is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue

            try:
                months_text = input("Nhập số tháng: ").strip()

                if not months_text.isdigit() or not 1 <= int(months_text) <= 600:
                    raise ValueError(
                        "Số tháng phải là số nguyên từ 1 đến 600"
                    )

                months = int(months_text)

                result = balance_after(principal, rate_bp, months)

                print(f"Sau {months} tháng: {money(result)}")

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Tính số tháng để đạt mục tiêu
        elif choice == "3":
            if principal is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue

            try:
                target_text = input("Nhập số tiền mục tiêu: ")
                target = parse_money(target_text)

                result = months_to_reach(
                    principal,
                    rate_bp,
                    target
                )

                print(
                    f"Cần {result} tháng để đạt "
                    f"{money(target)}."
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 4: Xem bảng số dư theo năm
        elif choice == "4":
            if principal is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue

            try:
                years_text = input("Nhập số năm: ").strip()

                if not years_text.isdigit() or not 1 <= int(years_text) <= 600:
                    raise ValueError(
                        "Số năm phải là số nguyên từ 1 đến 600"
                    )

                years = int(years_text)

                table = yearly_table(principal, rate_bp, years)

                for index, amount in enumerate(table, start=1):
                    print(f"Năm {index}: {money(amount)}")

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 5: Thoát
        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break

        # Lựa chọn không hợp lệ
        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
