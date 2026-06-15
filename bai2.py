# Hậu quả để points public: Mất an toàn dữ liệu. Thu ngân có thể vô tình gán số âm hoặc chữ, làm sai lệch logic đổi thưởng và gây crash phần mềm ở các phép tính cộng/trừ sau đó.
# Bộ lọc cho __points: Để bảo vệ dữ liệu, cần che giấu biến thành __points, sau đó dùng @property để đọc điểm và @points.setter để chặn/lọc các giá trị không hợp lệ (bắt buộc là int và >= 0).
# Dư thừa self: Hàm is_eligible_for_voucher chỉ xét số tiền hóa đơn (bill_amount), hoàn toàn không dùng thông tin của thẻ. Việc ép dùng self khiến ta phải tạo ra một object (thẻ) vô nghĩa thì mới gọi được hàm.
# Giải pháp hàm tiện ích: Cần dùng @staticmethod. Decorator này giúp hàm hoạt động độc lập, gọi thẳng bằng tên Class (MemberCard.is_eligible_for_voucher). Nó khác @classmethod ở chỗ không nhận tham số ngầm định (cls) đại diện cho Class.

# Hệ thống Thẻ thành viên Rikkei Coffee (Đã Refactor)
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        # Khởi tạo giá trị ban đầu an toàn
        self.__points = 0 
        # Kích hoạt setter ngay từ lúc khởi tạo để validate dữ liệu đầu vào
        self.points = points  

    # Dùng @property để cho phép đọc điểm
    @property
    def points(self):
        return self.__points

    # Dùng setter để kiểm duyệt dữ liệu gán vào
    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            # Sẽ tự động gọi getter để lấy __points ra cộng, sau đó gọi setter để gán lại
            self.points += amount 
        else:
            print("Số điểm cộng thêm không hợp lệ!")

    # Chuyển thành Static Method vì không cần dùng trạng thái của object (self)
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


# --- KỊCH BẢN THAO TÁC SAU KHI SỬA LỖI ---

card1 = MemberCard("Le Van C", 100)

print("--- Bắt đầu test gán điểm sai ---")
# 1. Thu ngân gõ nhầm, gán điểm thành số âm hoặc chuỗi
card1.points = -50        # Sẽ in ra: Dữ liệu điểm không hợp lệ!
card1.points = "một trăm" # Sẽ in ra: Dữ liệu điểm không hợp lệ!

print("\n--- Kiểm tra kết quả ---")
# 2. Thu ngân muốn kiểm tra nhanh hóa đơn (Gọi trực tiếp từ Class, không cần thông qua card1)
result = MemberCard.is_eligible_for_voucher(250000) 

print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}") 
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")