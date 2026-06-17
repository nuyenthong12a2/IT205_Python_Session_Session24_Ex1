# Phân tích
# 1. order_table1.total_amount =0 = Vi phạm nghiêm trọng tính đóng gói hành động này thì bất kỳ ai cũng có thể xem được và chỉnh sữa thông tin
# 2. total_amount => Thành đổi __total_amount (thêm 2 dấu gạch bên dưới ở đầu)+> chặn quyền truy cập từ người khác
# 3. Chỉ đọc được giá tiền không được sửa
# Sử dụng decorator . cho phép sử dụng 1 phương thức chỉ đọc khi được gọi từ bên ngoài
# self.vat_rate = new_rate dòng lệnh này lại tạo ra một biến Instance (Instance Attribute) mới mang tên vat_rate chỉ dành riêng cho đối tượng self
# 5. Cấu trúc lại # Decorator @ classmethod

# Hệ thống quản lý hóa đơn Rikkei Coffee đã được sửa lỗi
class CoffeeOrder:
    # Thuộc tính của lớp (Class Attribute)
    vat_rate = 0.10  # Mặc định thuế VAT là 10%

    def __init__(self, table_number):
        self.table_number = table_number
      
        self.__total_amount = 0  

  
    @property
    def total_amount(self):
        return self.__total_amount

  
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

   
    def calculate_final_bill(self):
   
        return self.__total_amount + (self.__total_amount * CoffeeOrder.vat_rate)

   
    @classmethod
    def update_vat_rate(cls, new_rate):
        cls.vat_rate = new_rate




print("--- KHỞI TẠO HÓA ĐƠN ---")
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

order_table1.add_item(50000) 
order_table2.add_item(30000) 

print(f"Tổng tiền ban đầu Bàn 1: {order_table1.total_amount} VNĐ")


print("\n--- PHÁT HIỆN GIAN LẬN ---")
try:
    order_table1.total_amount = 0
except AttributeError as e:
    print(f"Hệ thống chặn gian lận thành công! Lỗi: {e}")


print("\n--- CẬP NHẬT THUẾ VAT ---")

CoffeeOrder.update_vat_rate(0.08) 

print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill()} VNĐ")
print(f"Tổng tiền Bàn 2 (sau VAT): {order_table2.calculate_final_bill()} VNĐ")
print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate}")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate}")
