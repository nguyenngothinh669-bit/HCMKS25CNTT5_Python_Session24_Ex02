# Hệ thống Thẻ thành viên Rikkei Coffee (Đã sửa lỗi)
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0  # Khởi tạo giá trị mặc định an toàn
        self.points = points  # Tận dụng setter ngay trong lúc khởi tạo để kiểm duyệt

    # Đọc dữ liệu điểm (Getter)
    @property
    def points(self):
        return self.__points

    # Kiểm duyệt dữ liệu khi gán (Setter)
    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        # Cộng điểm thông qua setter để tự động được validate
        self.points += amount

    # Hàm tiện ích độc lập không phụ thuộc vào trạng thái đối tượng
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


# --- KỊCH BẢN KIỂM THỬ (TEST CASES) ---

card1 = MemberCard("Le Van C", 100)

# 1. Thu ngân gõ nhầm, gán điểm thành số âm hoặc chuỗi
print("--- Test gán dữ liệu sai ---")
card1.points = -50      # Sẽ in ra: Dữ liệu điểm không hợp lệ!
card1.points = "mười"   # Sẽ in ra: Dữ liệu điểm không hợp lệ!

# 2. Kiểm tra lại điểm (vẫn được bảo toàn là 100)
print(f"\nKhách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")

# 3. Thu ngân kiểm tra nhanh hóa đơn khách vãng lai bằng Static Method
print("\n--- Test hàm Utility (Static Method) ---")
bill_to_check = 250000
result = MemberCard.is_eligible_for_voucher(bill_to_check)

print(f"Hóa đơn {bill_to_check} VNĐ có được tặng Voucher không? {result}")