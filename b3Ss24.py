class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        if len(card_id) == 4 and card_id.startswith("RC") and card_id[2:].isdigit():
            return True
        return False

    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value

    def earn_points(self, bill_amount):
        if bill_amount > 0:
            earned = bill_amount // 10000
            self.__points += earned
            
            print(f"Số điểm được tích: {earned}")
            print(f"Tổng điểm hiện tại: {self.__points}")

            if self.__points >= 100 and self.__tier == "Standard":
                self.__tier = "VIP"
                print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")
            
            print(f"Hạng thẻ hiện tại: {self.__tier}")
        else:
            print("Hóa đơn không hợp lệ!")

    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            print("Số điểm sử dụng phải lớn hơn 0.")
            return

        if points_to_use > self.__points:
            print("\nKhông thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {self.__points}")
            print("Điểm cũ được giữ nguyên:")
            print(f"Số điểm sau giao dịch: {self.__points}")
            return
        
        self.__points -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd
        
        print(f"\nĐã trừ {points_to_use} điểm.")
        print(f"Khách hàng được giảm giá {discount:,.0f} VNĐ vào hóa đơn!")
        print(f"Số điểm còn lại: {self.__points}")
        print(f"Hạng thẻ hiện tại: {self.__tier}")


def find_card(database, card_id):
    for card in database:
        if card.card_id == card_id:
            return card
    return None

def main():
    card1 = MemberCard("RC01", "Nguyen Van A")
    card1._MemberCard__points = 150 
    card1._MemberCard__tier = "VIP"
    
    card2 = MemberCard("RC02", "Tran Thi B")
    card2._MemberCard__points = 20
    
    cards_database = [card1, card2]

    while True:
        print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
        print("1. Xem danh sách thẻ thành viên")
        print("2. Đăng ký thẻ mới")
        print("3. Khách mua hàng (Tích điểm)")
        print("4. Khách dùng điểm (Đổi ưu đãi)")
        print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
        print("6. Thoát chương trình")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case '1':
                print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")
                if not cards_database:
                    print("Chưa có thẻ nào trong hệ thống.")
                else:
                    for idx, card in enumerate(cards_database, 1):
                        print(f"{idx}. Mã: {card.card_id} | Tên: {card.name:<15} | Điểm: {card.points:<3} | Hạng: {card.tier}")

            case '2':
                print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
                card_id = input("Nhập mã thẻ: ").strip().upper()
                
                if not MemberCard.is_valid_card_id(card_id):
                    print("Mã thẻ không hợp lệ! Vui lòng bắt đầu bằng 'RC' và 2 chữ số (VD: RC03).")
                    continue
                
                if find_card(cards_database, card_id):
                    print("\nMã thẻ đã tồn tại trong hệ thống!\nVui lòng kiểm tra lại.")
                    continue
                    
                name = input("Nhập tên khách hàng: ").strip().title()
                new_card = MemberCard(card_id, name)
                cards_database.append(new_card)
                
                print("\nĐăng ký thẻ thành viên thành công!")
                print(f"Mã thẻ: {new_card.card_id}")
                print(f"Tên khách hàng: {new_card.name}")
                print(f"Điểm ban đầu: {new_card.points}")
                print(f"Hạng thẻ: {new_card.tier}")

            case '3':
                print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
                card_id = input("Nhập mã thẻ: ").strip().upper()
                card = find_card(cards_database, card_id)
                
                if not card:
                    print("Không tìm thấy mã thẻ này trong hệ thống.")
                    continue
                    
                try:
                    bill_amount = int(input("Nhập tổng tiền hóa đơn: "))
                    print(f"\nKhách hàng: {card.name}")
                    print(f"Hóa đơn: {bill_amount:,.0f} VNĐ")
                    card.earn_points(bill_amount)
                except ValueError:
                    print("Số tiền nhập vào không hợp lệ!")

            case '4':
                print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
                print(f"Tỷ giá hiện tại là:\n1 điểm = {MemberCard.point_value_vnd:,.0f} VNĐ")
                card_id = input("Nhập mã thẻ: ").strip().upper()
                card = find_card(cards_database, card_id)
                
                if not card:
                    print("Không tìm thấy mã thẻ này trong hệ thống.")
                    continue
                    
                try:
                    points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
                    card.redeem_points(points_to_use)
                except ValueError:
                    print("Số điểm nhập vào không hợp lệ!")

            case '5':
                print("\n--- CẬP tự TỶ GIÁ QUY ĐỔI ĐIỂM ---")
                print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,.0f} VNĐ")
                try:
                    new_rate = int(input("Nhập tỷ giá mới cho 1 điểm: "))
                    MemberCard.update_point_value(new_rate)
                    print("\nCập nhật tỷ giá thành công!")
                    print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,.0f} VNĐ")
                except ValueError:
                    print("Tỷ giá phải là số nguyên!")

            case '6':
                print("\nCảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 6.")


main()