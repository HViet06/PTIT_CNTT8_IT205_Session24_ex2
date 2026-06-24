"""
Câu 1
Nếu thuộc tính points được để ở dạng public, người dùng có thể gán các giá trị không hợp lệ như số âm hoặc chuỗi. 
Điều này làm dữ liệu trong hệ thống bị sai lệch và có thể gây lỗi khi thực hiện các phép tính cộng, trừ hoặc tích điểm.
Câu 2
Để tạo bộ lọc kiểm tra dữ liệu trước khi cho phép gán giá trị mới cho __points, ta sử dụng Decorator @property kết hợp với @points.setter. 
Setter sẽ giúp kiểm tra dữ liệu đầu vào trước khi cập nhật thuộc tính.
Câu 3
Trong hàm is_eligible_for_voucher, tham số self là dư thừa vì hàm này không sử dụng bất kỳ thuộc tính hay phương thức nào của đối tượng. 
Nó chỉ kiểm tra giá trị của hóa đơn được truyền vào nên không cần gắn với một object cụ thể
Câu 4
Để gọi hàm trực tiếp bằng MemberCard.is_eligible_for_voucher(250000) mà không cần tạo đối tượng, ta sử dụng Decorator @staticmethod. 
Khác với @classmethod, Static Method không nhận tham số self hoặc cls, còn Class Method nhận tham số cls để làm việc với các thuộc tính và phương thức của lớp
"""
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points=0
        self.points=points
    @property
    def points(self):
        return self.__points
    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points=value
        else:
            print("Dữ liệu điểm không hợp lệ!")
    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points +=amount
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


card1 = MemberCard("Le Van C", 100)
card1.points = -50
result = MemberCard.is_eligible_for_voucher(250000)

print(f"Khách hàng: {card1.customer_name}")
print(f"Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250000 VNĐ có được tặng Voucher không? {result}")