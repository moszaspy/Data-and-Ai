# Control Flow & Loops | การควบคุมทิศทางของโปรแกรมและลูป (พื้นฐาน Python)
# Covers if/elif/else, nested-if, while loop, for loop, break/continue/pass/else, and nested loops.
# ครอบคลุม: เงื่อนไข if/elif/else, เงื่อนไขซ้อนกัน, ลูป while, ลูป for, คำสั่งควบคุมลูป และลูปซ้อนลูป

# ==============================================================================
# 1. Conditional Statements (if, if-else, if-elif-else, nested-if) | คำสั่งเงื่อนไข
# ==============================================================================

# --- 1.1 if (ทำเมื่อเงื่อนไขเป็นจริงเท่านั้น) ---
age = input("How old are you?:")
if int(age) < 20:                               # Convert input string to int before comparing (แปลงข้อความเป็นตัวเลขก่อนเทียบ)
    print(f"คุณอายุ "+age+" ยังเป็นผู้เยาว์")
print("คุณยังอายุ "+age+" ปี")                  # Outside if-block: always runs (อยู่นอก if จึงทำงานเสมอ)

# --- 1.2 if-else (เลือกทำ 1 จาก 2 ทาง: จริงทำ if, เท็จทำ else) ---
age = input("How old are you?")
if int(age) < 20:
    print(f"คุณอายุ {age} ยังเป็นผู้เยาว์")
else:
    print(f"คุณโตแล้วนี่")

# --- 1.3 if-elif-else (ตรวจหลายเงื่อนไขเรียงจากบนลงล่าง เจออันไหนจริงทำอันนั้นแล้วหยุด) ---
score = input("what is your score?")
if int(score) >= 80:
    print("A")
elif int(score) >= 70:                          # Checked only if score < 80 (ตรวจต่อเมื่อไม่เข้าเงื่อนไขบน)
    print("B")
elif int(score) >= 60:
    print("C")
else:                                           # Fallback when none match (เมื่อไม่เข้าเงื่อนไขใดเลย)
    print("D")
    print("Don't give up")
print("see you next tearm")

# --- 1.4 nested-if (if ซ้อน if: ใช้เมื่อมีเงื่อนไขย่อยข้างในอีกชั้น) ---
print("ราคาตั๋วเข้าชมงาน ผู้ใหญ่ 100 ดอลลาห์และเด็ก 50 ดอลลาห์")

ticket_adult = input("ตั๋วผู้ใหญ่กี่ใบ?")
ticket_child = input("ตั๋วเด็กกี่ใบ?")

adult_price = int(ticket_adult) * 100
child_price = int(ticket_child) * 50

member = input("มีบัตรสมาชิกหรือไม่?, Yes / No")

# กรณี 1: เป็นสมาชิก และซื้อบัตรเด็กด้วย
if member == "Yes" and int(ticket_child) != 0:
    if int(ticket_adult) + int(ticket_child) >= 10:
        print("สำหรับสมาชิกที่ซื้อบัตรเด็ก และซื้อตัวตั้งแต่ 10 ใบขึ้นไป ลด 50% ทุกที่นั่ง")
        total_price1 = (adult_price + child_price) * 0.5
        print(f"ลูกค้าได้ส่วนลดเหลือ {total_price1} ดอลลาห์")

    elif int(ticket_adult) + int(ticket_child) >= 3:
        print("สำหรับสมาชิกที่ซื้อบัตรเด็ก และซื้อตัวตั้งแต่ 3 ใบขึ้นไปจะได้รับส่วนลด 30%")
        # Note: ถ้าคิด "ราคาที่ต้องจ่ายหลังลด 30%" ปกติจะคูณ 0.7 (จ่าย 70%)
        total_price2 = (adult_price + child_price) * 0.3
        print(f"ลูกค้าได้ส่วนลดเหลือ {total_price2} ดอลลาห์")

# กรณี 2: เป็นสมาชิก แต่ไม่ได้ซื้อบัตรเด็ก
elif member == "Yes" and int(ticket_child) == 0:
    print("สำหรับสมาชิกที่ไม่ได้ซื้อบัตรเด็กจะได้รับส่วนลด 10 %")
    # Note: ถ้าคิด "ราคาที่ต้องจ่ายหลังลด 10%" ปกติจะคูณ 0.9 (จ่าย 90%)
    total_price3 = (adult_price + child_price) * 10
    print("ราคาตั๋วทั้งหมด" + str(total_price3) + "ดอลลาห์")
    print(f"ลูกค้าได้ส่วนลดเหลือ {total_price3} ดอลลาห์")

# กรณี 3: ไม่ได้เป็นสมาชิก
elif member == "No":
    print("ลูกค้าที่ไม่เป็นสมาชิกจะได้รับส่วนลด 5% ")
    # Note: ถ้าคิด "ราคาที่ต้องจ่ายหลังลด 5%" ปกติจะคูณ 0.95 (จ่าย 95%)
    total_price4 = (adult_price + child_price) * 0.5
    print("ราคาตั๋วทั้งหมด " + str(total_price4) + "ดอลลาห์")
    print(f"ลูกค้าได้ส่วนลดเหลือ {total_price4} ดอลลาห์")

# กรณี 4: พิมพ์อย่างอื่นที่ไม่ใช่ Yes หรือ No
else:
    print("ไม่สามารถระบุได้ว่าลูกค้าเป็นสมาชิกหรือไม่ จึงคำนวณราคาให้ไม่ได้")


# ==============================================================================
# 2. Loops (while & for) | การวนซ้ำ (ลูป)
# ==============================================================================

# --- 2.1 while loop (วนซ้ำตราบใดที่เงื่อนไขยังเป็นจริง) ---
count = 0
while count < 5:                                # Runs for 0, 1, 2, 3, 4 (ทำงานจนกว่า count จะถึง 5)
    print(count)
    count += 1                                  # Must update counter to avoid infinite loop (ต้องเพิ่มค่า ไม่งั้นลูปไม่รู้จบ)

# break: หยุดและออกจากลูปทันที
i = 1
while i <= 10:
    print(i)
    if i == 5:
        break                                   # Exit loop immediately when i == 5 (เจอ 5 แล้วออกเลย ไม่ทำต่อ)
    i += 2
print("จบการทำงาน")

# continue: ข้ามรอบปัจจุบันไปเริ่มรอบถัดไปทันที
i = 0
while i < 10:
    i += 2
    if i == 6:
        continue                                # Skip printing 6, jump to next iteration (ข้ามเลข 6 ไม่ปริ้น)
    print(i)

# else with while: ทำงานเมื่อลูปจบตามปกติ (ไม่ได้ออกด้วย break)
i = 0
while i <= 10:
    i += 2
    print(i)
else:
    print("จบการแสดงผลเลขคู่")

# pass: คำสั่งว่าง (ไม่ทำอะไรเลย ใช้จองที่ไว้ก่อนเพื่อไม่ให้ syntax error)
i = 0
while i <= 6:
    i += 2
    if i == 6:
        pass                                    # Placeholder: does nothing (ยังไม่ทำอะไรในเงื่อนไขนี้)
    print(i)


# --- 2.2 for loop (วนซ้ำตามจำนวนสมาชิกใน List, String, Dict หรือ range) ---

# Loop over a list (วนตามสมาชิกใน List)
scores = [85, 82, 55]
for score in scores:
    print(score)

# Loop over a string (วนทีละตัวอักษรใน String)
mystr = "Hello"
for x in mystr:
    print(x)

# Loop over a dictionary (วนใน Dictionary)
student = {"name": "moss", "age": 25}
for key in student:                             # Loops over keys only: "name", "age" (ได้เฉพาะชื่อ Key)
    print(key)

for key, value in student.items():              # Loops over both key and value (ได้ทั้ง Key และ Value คู่กัน)
    print(key, value)

# Loop with range(5) -> 0, 1, 2, 3, 4 (วนตามช่วงตัวเลข 0 ถึง 4)
for i in range(5):
    print(i)

# enumerate(): get both index and value at the same time (ได้ทั้งลำดับ index และค่าใน List)
for i, score in enumerate(scores):
    print(i, score)

# break in for loop (หยุดลูปเมื่อครบเงื่อนไข)
i = 1
for x in range(5):
    if i == 4:
        break                                   # Stop loop when i reaches 4 (หยุดเมื่อ i เท่ากับ 4)
    print("i = ", i, "x =", x, "i*x= ", i*x)
    i += 1
print("จบการทำงานของคำสั่ง for")

# continue in for loop (ข้ามรอบที่ x == 3)
for x in range(5):
    if x == 3:
        continue                                # Skip 3, prints 0, 1, 2, 4 (ข้ามเลข 3)
    print(x)
print("จบการทำงาน")

# else with for loop (ทำเมื่อวนครบทุกตัวโดยไม่โดน break)
color = ['read', 'green', 'blue']
for x in color:
    print(x)
else:
    print("จบการทำงานแม่สี")

# pass in for loop (ใช้เว้นว่างไว้ก่อน)
for x in range(1, 10, 2):                       # range(start, stop, step): 1, 3, 5, 7, 9
    pass

for x in range(5):
    if (x == 0 or x == 4):
        pass                                    # Skip 0 and 4 without doing anything (ไม่ทำอะไรกับ 0 และ 4)
    else:
        print(x)                                # Prints 1, 2, 3

# --- 2.3 Nested for loop (ลูปซ้อนลูป: ลูปนอก 1 รอบ ลูปในจะวนจนครบทุกรอบ) ---
things = ["shirt", "skirt"]
for x in color:                                 # Outer loop: colors (ลูปนอก: สี)
    for y in things:                            # Inner loop: items (ลูปใน: เสื้อ/กระโปรง)
        print(x, y)

# Visual example showing outer vs inner loop execution order (ตัวอย่างแสดงลำดับการวิ่งของลูปนอกและลูปใน)
color = ["red", "green"]
things = ["T-shirt", "skirt"]

for x in color:
    print("outer loop ", x)
    for y in things:
        print("***inner loop*** ", y)
        print(x, y)
    print("")                                   # Blank line between outer iterations (เว้นบรรทัดเมื่อจบลูปนอก 1 รอบ)