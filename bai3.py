from tabulate import tabulate


class MemberCard:
    # Class Attribute
    point_value_vnd = 1000

    def __init__(self, card_id, name, points=0):
        self.card_id = card_id
        self.name = name
        self.__points = points
        self.__tier = "VIP" if points >= 100 else "Standard"

    # Getter
    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    # Static Method
    @staticmethod
    def is_valid_card_id(card_id):
        return (
            len(card_id) == 4
            and card_id.startswith("RC")
            and card_id[2:].isdigit()
        )

    # Instance Method
    def earn_points(self, bill_amount):
        earned = bill_amount // 10000
        self.__points += earned

        old_tier = self.__tier

        if self.__points >= 100:
            self.__tier = "VIP"

        return earned, old_tier != self.__tier

    # Instance Method
    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            return False, 0

        if points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use

        discount = points_to_use * MemberCard.point_value_vnd

        return True, discount

    # Class Method
    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value


cards_database = [
    MemberCard("RC01", "Nguyen Van A", 150),
    MemberCard("RC02", "Tran Thi B", 20)
]


def find_member(card_id):
    for member in cards_database:
        if member.card_id == card_id:
            return member
    return None


def display_members():
    if not cards_database:
        print("Danh sách trống!")
        return

    data = []

    for member in cards_database:
        data.append([
            member.card_id,
            member.name,
            member.points,
            member.tier
        ])

    print(tabulate(
        data,
        headers=["Mã thẻ", "Tên khách hàng", "Điểm", "Hạng"],
        tablefmt="grid"
    ))


def register_member():
    print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

    card_id = input("Nhập mã thẻ: ").strip()

    if not MemberCard.is_valid_card_id(card_id):
        print("Mã thẻ không hợp lệ!")
        print("Ví dụ hợp lệ: RC01, RC99")
        return

    if find_member(card_id):
        print("Mã thẻ đã tồn tại trong hệ thống!")
        return

    name = input("Nhập tên khách hàng: ").strip().title()

    member = MemberCard(card_id, name)

    cards_database.append(member)

    print("\nĐăng ký thành công!")
    print(f"Mã thẻ: {member.card_id}")
    print(f"Tên khách hàng: {member.name}")
    print(f"Điểm ban đầu: {member.points}")
    print(f"Hạng thẻ: {member.tier}")


def earn_points_menu():
    print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

    card_id = input("Nhập mã thẻ: ").strip()

    member = find_member(card_id)

    if not member:
        print("Không tìm thấy thẻ!")
        return

    try:
        bill_amount = int(input("Nhập tổng tiền hóa đơn: "))
    except ValueError:
        print("Số tiền không hợp lệ!")
        return

    earned, upgraded = member.earn_points(bill_amount)

    print(f"\nKhách hàng: {member.name}")
    print(f"Hóa đơn: {bill_amount:,} VNĐ")
    print(f"Số điểm được tích: {earned}")
    print(f"Tổng điểm hiện tại: {member.points}")

    if upgraded:
        print("\nChúc mừng! Khách hàng đã được nâng hạng VIP.")

    print(f"Hạng thẻ hiện tại: {member.tier}")


def redeem_points_menu():
    print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")

    print(
        f"Tỷ giá hiện tại: 1 điểm = "
        f"{MemberCard.point_value_vnd:,} VNĐ"
    )

    card_id = input("Nhập mã thẻ: ").strip()

    member = find_member(card_id)

    if not member:
        print("Không tìm thấy thẻ!")
        return

    try:
        points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
    except ValueError:
        print("Điểm không hợp lệ!")
        return

    success, discount = member.redeem_points(points_to_use)

    if not success:
        print("\nKhông thể đổi điểm!")

        if points_to_use > member.points:
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")

        print(f"Điểm hiện tại của khách: {member.points}")
        print(f"Số điểm sau giao dịch: {member.points}")
        return

    print(f"\nĐã trừ {points_to_use} điểm.")
    print(
        f"Khách hàng được giảm giá "
        f"{discount:,} VNĐ vào hóa đơn!"
    )
    print(f"Số điểm còn lại: {member.points}")
    print(f"Hạng thẻ hiện tại: {member.tier}")


def update_rate_menu():
    print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")

    print(
        f"Tỷ giá hiện tại: "
        f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
    )

    try:
        new_value = int(
            input("Nhập tỷ giá mới cho 1 điểm: ")
        )

        if new_value <= 0:
            print("Tỷ giá phải lớn hơn 0!")
            return

    except ValueError:
        print("Dữ liệu không hợp lệ!")
        return

    MemberCard.update_point_value(new_value)

    print("\nCập nhật tỷ giá thành công!")
    print(
        f"Tỷ giá mới: "
        f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
    )


def main():
    while True:
        try:
            choice = int(input("""
===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====
1. Xem danh sách thẻ thành viên
2. Đăng ký thẻ mới
3. Khách mua hàng (Tích điểm)
4. Khách dùng điểm (Đổi ưu đãi)
5. Cập nhật tỷ giá quy đổi điểm
6. Thoát chương trình
=================================================
Chọn chức năng: """))

            match choice:
                case 1:
                    display_members()

                case 2:
                    register_member()

                case 3:
                    earn_points_menu()

                case 4:
                    redeem_points_menu()

                case 5:
                    update_rate_menu()

                case 6:
                    print(
                        "Cảm ơn bạn đã sử dụng hệ thống "
                        "thẻ thành viên Rikkei Coffee!"
                    )
                    break

                case _:
                    print("Lựa chọn không hợp lệ!")

        except ValueError:
            print("Vui lòng nhập số!")


main()