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
<<<<<<< Updated upstream:1.Python/1.basic.py
=======

# ============================================================
# 3.Operators
# ============================================================
# Expression, Operator, Operand

# 3.1.Arithmetic operators (ตัวดำเนินการทางคณิตศาสตร์)
print("3 + 2 =", 3+2)
print("3 - 2 =", 3-2)
print("3 * 2 =", 3*2)
print("3 / 2 =", 3/2)
print("3 % 2 =", 3%2)
print("3**2 =", 3**2)
print("3//2 =", 3//2)

# 3.2 Comparison Operators
print("5==5", 5==5)
print("5!=3", 5!=3)
print("5>3", 5>3)
print("5<3", 5<3)
print("5>=5", 5>=5)
print("5<=5", 5<=5)

# 3.3 Logical Operators
a = 5 < 4
b = 10 < 20
print("a = ", a)
print("b = ", b)
print("a and b = ", a and b)
print("a or b =", a or b)
print("not a =", not a)
print("not b =", not b)

# 3.4 Bitwise operators: ใช้สำหรับการเทียบบิตของเลขฐานสอง (&, |, ^, ~)
a = 10
b = 2
# เรียกใช้ฟังก์ชัน bin() เพื่อแปลงค่าตัวเลขจากฐาน 10 เป็น ฐาน 2
print("เลข 10 ฐานสิบ มีค่าเท่ากับ", bin(a), "ฐานสอง")
print("เลข 2 ฐานสิบ มีค่าเท่ากับ", bin(b), "ฐานสอง")
print("a & b = ", a&b)
print("a | b =", a|b)
print("~a =", ~a)
print("a<<b =", a<<b)

# 3.5 Assignment operators
a = 3
print("a = ", a)
b = c = d = e = f = g = h = i = j = k = l = m = 4
print("b c d e f g h i j k l m = 4")
b += 3
print("b += 3 = ", b)
c-=3
print("c-=3 =", c)
d *= 3
print("d*=3 =", d)
e/=3
print("d/3 =", e)
f%=3
print("f%=3 =", f)
g//=3
print("g//=3 = ", g)
h**=3
print("h**=3 =", h)
i&=3
print("i&=3 =", i)
j|=3
print("j|=3 =", j)
l<<=3
print("l<<=3", l)
m>>=3
print("m>>3 =", m)

# 3.6 Identity operators: บอกว่า object เหมือนกันไหม
a = ["red", "green", "blue"]
b = ["red", "green", "blue"]
c = a

print(a is c)           # True
print(a is b)           # False
print(a is not c)       # Flase
print(a is not b)       # True

# 3.7 Membership operators
a = ["red", "green", "blue"]

print("red" in a)
print("blue" not in a)

# นอกจากนี้ยังต้องคำนึงถีงลำดับความสำคัญของ Operator ด้วยซึ่งควรศึกษาเพิ่มเติม

# Explicit type conversion (Type casting)

print("การหาพื้นที่สี่เหลี่ยมผืนผ้า")
width = input("กรุณาระบุความกว้าง :")
length = input("กรุณาระบุความยาว :")
area = int(width)*int(length)
print("พื้นที่สี่เหลี่ยมผืนผ้า =", area)

apple_price = 85
orange_price  = 50
total_price = apple_price + orange_price
print("Apple price " + str(apple_price) + " Bath")
print("Orange price " + str(orange_price) + " Bath")
print("Total cost " + str(total_price) + " bath")
>>>>>>> Stashed changes:1.python/1.basic.py
