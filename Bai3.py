n = int(input("Nhập số lượng hóa đợn trong ca: "))

l = []

for i in range(n):
    a = int(input(f"Nhập giá trị hóa đơn thú {i+1}: "))
    l.append(a)

print(f"Hóa đơn giá trị cao nhất là {max(l)}")
print(f"Hóa đơn giá trị bé nhất là {min(l)}")