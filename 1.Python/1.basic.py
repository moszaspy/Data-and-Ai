# ========================================================
# 1. Variables (ตัวแปร)
# ========================================================

# 1.1 Output with print()
print("Hello world")  # Text (ข้อความ)
print(42)             # Number (ตัวเลข)

# 1.2 Multiple assignment (กำหนดค่าหลายตัวแปรพร้อมกัน)
a, b, c = 1, 5, "Hello world"
print(a, b, c)

# 1.3 User input with input() & f-string
name = input("What is your name?: ")
age = input("How old are you?: ")
print("Customer name is", name)
print(f"Customer name is {name}, and {age} years old.")

# 1.4 Reassigning variables (การเปลี่ยนค่าตัวแปร)
x = 100
y = x
print(x, y)

y = "abc"
print(y)


# ========================================================
# 2. Data Types & Collections (ชนิดข้อมูล)
# int, float, complex, bool, str, list, tuple, set, dict
# ========================================================

# 2.1 Numeric Types (ตัวเลข)
# จำนวนเต็ม int
num_base10 = 10       # Decimal / ฐาน 10 (10)
num_base2 = bin(10)   # Binary  / ฐาน 2  (0b1010)
num_base8 = oct(10)   # Octal   / ฐาน 8  (0o12)
num_base16 = hex(10)  # Hex     / ฐาน 16 (0xa)
print(num_base10, num_base2, num_base8, num_base16)

# Float จำนวนเต็มทศนิยม
floats1 = 15.33
floats2 = 3.14

# Complex numbers (จำนวนเชิงซ้อน)
c_num1 = complex(-4.5, 2)
c_num2 = -4.5 + 2j  # Same as complex(-4.5, 2)
c_num3 = 5.5 + 2j

print("c_num1:", c_num1, "| real:", c_num1.real, "| imag:", c_num1.imag)
print("c_num1 == c_num2:", c_num1 == c_num2)
print("c_num2 + c_num3 =", c_num2 + c_num3)
print("c_num2 * 2 =", c_num2 * 2)


# 2.2 Boolean (ตรรกะ: True / False)
print(2 < 3)  # True
print(7 > 9)  # False


# 2.3 String (ข้อความ)
msg = "Hello"
print(msg[1], len(msg))  # 'e', 5

# String slicing (การตัดช่วงข้อความ)
text = "Hello python"
print(text[0:5])     # Hello
print(text[6:12])    # python
print(text[:5])      # Hello
print(text[-12:-7])  # Hello
print(text[-6:])     # python

# Remove prefix / suffix (ตัดคำนำหน้า / คำต่อท้าย)
word = "HelloPython"
print(word.removeprefix("Hello"))  # Python
print(word.removesuffix("thon"))   # HelloPy


# 2.4 List [] (แก้ไขค่าได้ / Mutable, Ordered)
prices = [550, 1359.75, 820.5, 200]
fruits = ["apple", "orange", "kiwi"]
print(prices, fruits)

numbers = [10, 20, 30]
numbers.append(40)              # Add to end
numbers.insert(2, 25)           # Insert at index 2
numbers.extend([50, 60, 70])    # Append multiple items
numbers.remove(20)              # Remove first occurrence of 20
del numbers[2]                  # Delete by index
numbers.pop()                   # Remove & return last item

print("Index of 50:", numbers.index(50))
numbers.append(20)
print("Count of 20:", numbers.count(20))

numbers.sort()
numbers.reverse()
numbers.sort(reverse=True)
numbers_copy = numbers.copy()
print("Sorted desc copy:", numbers_copy)


# 2.5 Tuple () (แก้ไขค่าไม่ได้ / Immutable, Ordered)
tuple1 = ("Heart", "Oval", 5, 5)
tuple2 = (5, 1, 10, 20, 100)

print("Length:", len(tuple1))
print("Count of 5:", tuple1.count(5))
print("Index of 'Oval':", tuple1.index("Oval"))
print("any / all:", any(tuple1), all(tuple2))
print("max / min / sum:", max(tuple2), min(tuple2), sum(tuple2))
print("sorted:", sorted(tuple2))  # Returns a new list


# 2.6 Set {} (ไม่มีลำดับและ index / Unordered, Unique)
s = {1, 2, 3, 4, 5}
s.add(6)                  # เพิ่ม 1 ค่า
s.update(["7", "8", "9"]) # เพิ่มหลายค่า
s.remove(3)               # ลบค่า (Error ถ้าไม่พบ)
s.discard(4)              # ลบค่า (ไม่ Error ถ้าไม่พบ)
print("Set:", s)


# 2.7 Dictionary {key: value}
rating_dict = {
    "A": "Very Good",
    "B": "Good",
    "C": "Fair",
}

for key, value in rating_dict.items():
    print(key, "->", value)

print("Grade A:", rating_dict["A"])

# Merging dictionaries (รวม Dictionary)
dict_a = {"A": "Ant", "B": "Bird", "C": "Cat"}
dict_b = {"A": "Aunt", "B": "Boy"}

merged = dict_a | dict_b  # New merged dict
print("Merged:", merged)

dict_a |= dict_b          # Update dict_a in place
dict_copy = dict_a.copy()
print("Copy:", dict_copy)

# Common dict methods
cubes = dict.fromkeys([1, 2, 3], 10)
print("get(1):", cubes.get(1), "| get(99):", cubes.get(99, "Not found"))
print("keys:", list(dict_a.keys()))
print("values:", list(dict_a.values()))
print("items:", list(dict_a.items()))

dict_a.setdefault("D", "Dog")  # Add key if missing
dict_a.pop("B")                # Remove by key
dict_a.popitem()               # Remove last inserted pair
print("After pop/popitem:", dict_a)

dict_a.clear()                 # Remove all items
print("Cleared:", dict_a)

# ========================================================
# 3. Operators (ตัวดำเนินการ)
# ========================================================

# 3.1 Arithmetic Operators (ตัวดำเนินการทางคณิตศาสตร์)
print("3 + 2 =", 3 + 2)    # บวก (Addition)
print("3 - 2 =", 3 - 2)    # ลบ (Subtraction)
print("3 * 2 =", 3 * 2)    # คูณ (Multiplication)
print("3 / 2 =", 3 / 2)    # หาร (Division -> float)
print("3 // 2 =", 3 // 2)  # หารเอาเฉพาะจำนวนเต็ม (Floor division)
print("3 % 2 =", 3 % 2)    # หารเอาเศษ (Modulo)
print("3 ** 2 =", 3 ** 2)  # ยกกำลัง (Exponent)

# 3.2 Comparison Operators (ตัวดำเนินการเปรียบเทียบ -> True / False)
print("5 == 5:", 5 == 5)   # เท่ากับ
print("5 != 3:", 5 != 3)   # ไม่เท่ากับ
print("5 > 3:", 5 > 3)     # มากกว่า
print("5 < 3:", 5 < 3)     # น้อยกว่า
print("5 >= 5:", 5 >= 5)   # มากกว่าหรือเท่ากับ
print("5 <= 5:", 5 <= 5)   # น้อยกว่าหรือเท่ากับ

# 3.3 Logical Operators (ตัวดำเนินการตรรกะ)
a = 5 < 4    # False
b = 10 < 20  # True
print("a =", a, "| b =", b)
print("a and b =", a and b)  # True เมื่อเป็นจริงทั้งคู่
print("a or b =", a or b)    # True เมื่อมีอย่างน้อย 1 ตัวเป็นจริง
print("not a =", not a)      # กลับค่า True <-> False
print("not b =", not b)

# 3.4 Bitwise Operators (ตัวดำเนินการระดับบิต: &, |, ^, ~, <<, >>)
a, b = 10, 2
print("10 in binary:", bin(a))  # 0b1010
print("2 in binary:", bin(b))   # 0b10
print("a & b =", a & b)         # AND:  1010 & 0010 = 2
print("a | b =", a | b)         # OR:   1010 | 0010 = 10
print("a ^ b =", a ^ b)         # XOR:  1010 ^ 0010 = 8
print("~a =", ~a)               # NOT:  -(a + 1) = -11
print("a << b =", a << b)       # Shift left  2 bits = 40
print("a >> b =", a >> b)       # Shift right 2 bits = 2

# 3.5 Assignment Operators (ตัวดำเนินการกำหนดค่า)
# ใช้เขียนย่อแทน n = n + 3 เป็น n += 3
n = 4
n += 3;  print("n += 3  ->", n)   # 7
n -= 3;  print("n -= 3  ->", n)   # 4
n *= 3;  print("n *= 3  ->", n)   # 12
n /= 3;  print("n /= 3  ->", n)   # 4.0
n %= 3;  print("n %= 3  ->", n)   # 1.0

m = 10
m //= 3; print("m //= 3 ->", m)   # 3
m **= 3; print("m **= 3 ->", m)   # 27

# Bitwise assignment
bit = 4  # 0b100
bit &= 3;  print("bit &= 3  ->", bit)  # 0
bit |= 3;  print("bit |= 3  ->", bit)  # 3
bit <<= 2; print("bit <<= 2 ->", bit)  # 12
bit >>= 1; print("bit >>= 1 ->", bit)  # 6

# 3.6 Identity Operators (เช็กว่าเป็น object เดียวกันใน memory หรือไม่)
list_a = ["red", "green", "blue"]
list_b = ["red", "green", "blue"]
list_c = list_a

print("list_a == list_b:", list_a == list_b)      # True  (ค่าเหมือนกัน)
print("list_a is list_b:", list_a is list_b)      # False (คนละ object ใน memory)
print("list_a is list_c:", list_a is list_c)      # True  (ชี้ไปที่ object เดียวกัน)
print("list_a is not list_c:", list_a is not list_c)  # False
print("list_a is not list_b:", list_a is not list_b)  # True

# 3.7 Membership Operators (เช็กว่ามีสมาชิกอยู่ในชุดข้อมูลหรือไม่)
colors = ["red", "green", "blue"]
print("'red' in colors:", "red" in colors)          # True
print("'blue' not in colors:", "blue" not in colors)  # False


# ========================================================
# 4. Type Casting (การแปลงชนิดข้อมูล)
# ========================================================

# str -> int (แปลงข้อความจาก input เป็นตัวเลขเพื่อคำนวณ)
print("การหาพื้นที่สี่เหลี่ยมผืนผ้า")
width = int(input("กรุณาระบุความกว้าง: "))
length = int(input("กรุณาระบุความยาว: "))
area = width * length
print("พื้นที่สี่เหลี่ยมผืนผ้า =", area)

# int -> str (แปลงตัวเลขเป็นข้อความเพื่อนำไปต่อสตริง)
apple_price = 85
orange_price = 50
total_price = apple_price + orange_price
print("Apple price " + str(apple_price) + " Baht")
print("Orange price " + str(orange_price) + " Baht")
print("Total cost " + str(total_price) + " Baht")

