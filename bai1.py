# (1) Phân tích lỗi (Code Review)

# Giải thích chi tiết tại sao dòng print(f"Chiến binh {w1.name}...") lại văng lỗi AttributeError? 
# Lập trình viên đã thiếu cú pháp gì trong hàm __init__ của lớp Warrior?
# Lỗi xảy ra vì trong hàm __init__ của lớp Warrior, lập trình viên đã không gọi hàm khởi tạo của lớp cha Character.
# Do đó, các thuộc tính name, hp, attack_power không được khởi tạo cho đối tượng Warrior.
# Khi truy cập w1.name, Python không tìm thấy thuộc tính này trong đối tượng Warrior và gây ra lỗi AttributeError.

# Nếu không dùng super().__init__(...), làm cách nào khác (dù không được khuyến khích) 
# để gọi hàm khởi tạo của Character trực tiếp từ bên trong Warrior?
# Có thể gọi trực tiếp Character.__init__(self, name, hp, attack_power) trong hàm __init__ của Warrior.
# Tuy nhiên cách này không được khuyến khích vì khi thay đổi tên lớp cha sẽ phải sửa nhiều nơi.

# Bài toán Toán tử: Giả sử Lỗi 1 đã được sửa. Khi chương trình chạy đến dòng if w1 > w2:, 
# console sẽ in ra lỗi (Exception) tên là gì? Tại sao dấu > lại vô tác dụng với 2 đối tượng tự định nghĩa?
# Lỗi sẽ là TypeError: '>' not supported between instances of 'Warrior' and 'Warrior'.
# Dấu > vô tác dụng vì Python không biết cách so sánh 2 đối tượng Warrior phức tạp.
# Python cần được hướng dẫn tiêu chí so sánh thông qua các magic method.

# Để dấu > hoạt động và so sánh 2 chiến binh dựa trên hàm get_total_power(), 
# bạn cần khai báo thêm "Dunder method" (Magic method) nào vào trong lớp Warrior? 
# Hàm này nhận vào mấy tham số?
# Cần khai báo phương thức __gt__(self, other) trong lớp Warrior.
# Hàm này nhận vào 2 tham số: self (đối tượng hiện tại) và other (đối tượng được so sánh).

# (2) Sửa lỗi (Refactoring)

class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor
    
    def get_total_power(self):
        return self.attack_power + self.bonus_armor
    
    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()

w1 = Warrior("Arthur", 1000, 150, 50)
w2 = Warrior("Lancelot", 900, 180, 10)

print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")