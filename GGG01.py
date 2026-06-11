import math

# ========================================
#   โปรแกรมคำนวณพื้นที่และเส้นรอบวง
#   พัฒนาจากโค้ดต้นแบบ by นักเรียน
# ========================================

history = []  # บันทึกประวัติการคำนวณ

def print_header():
    print("=" * 45)
    print("   📐 โปรแกรมคำนวณพื้นที่และเส้นรอบวง")
    print("=" * 45)

def print_menu():
    print("\nเลือกรูปทรงที่ต้องการคำนวณ:")
    print("  1. สี่เหลี่ยมมุมฉาก")
    print("  2. วงกลม")
    print("  3. สามเหลี่ยม")
    print("  4. ดูประวัติการคำนวณ")
    print("  5. ออกจากโปรแกรม")
    print("-" * 45)

def get_positive_number(prompt):
    """รับตัวเลขบวกจากผู้ใช้ พร้อมตรวจสอบข้อผิดพลาด"""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("  ⚠️  กรุณาใส่ตัวเลขที่มากกว่า 0")
            else:
                return value
        except ValueError:
            print("  ⚠️  กรุณาใส่ตัวเลขเท่านั้น")

def print_result(shape, area, perimeter, details):
    """แสดงผลลัพธ์แบบสวยงาม"""
    print("\n" + "=" * 45)
    print(f"  ✅ ผลลัพธ์: {shape}")
    print("-" * 45)
    for label, value in details.items():
        print(f"  {label}: {value}")
    print(f"  พื้นที่        : {area:.2f} ตารางหน่วย")
    print(f"  เส้นรอบวง      : {perimeter:.2f} หน่วย")
    print("=" * 45)

def calc_rectangle():
    print("\n📏 สี่เหลี่ยมมุมฉาก")
    w = get_positive_number("  ใส่ความกว้าง : ")
    l = get_positive_number("  ใส่ความยาว  : ")
    area = w * l
    perimeter = 2 * (w + l)
    print_result("สี่เหลี่ยมมุมฉาก", area, perimeter,
                 {"  ความกว้าง": f"{w:.2f}", "  ความยาว  ": f"{l:.2f}"})
    history.append(f"สี่เหลี่ยมมุมฉาก ({w}x{l}) → พื้นที่={area:.2f}, รอบวง={perimeter:.2f}")

def calc_circle():
    print("\n⭕ วงกลม")
    r = get_positive_number("  ใส่รัศมี : ")
    area = math.pi * r ** 2
    perimeter = 2 * math.pi * r
    print_result("วงกลม", area, perimeter,
                 {"  รัศมี": f"{r:.2f}"})
    history.append(f"วงกลม (r={r}) → พื้นที่={area:.2f}, รอบวง={perimeter:.2f}")

def calc_triangle():
    print("\n🔺 สามเหลี่ยม")
    a = get_positive_number("  ใส่ด้านที่ 1 : ")
    b = get_positive_number("  ใส่ด้านที่ 2 : ")
    c = get_positive_number("  ใส่ด้านที่ 3 : ")
    # ตรวจสอบว่าสร้างสามเหลี่ยมได้จริง
    if a + b <= c or a + c <= b or b + c <= a:
        print("  ⚠️  ด้านที่ใส่ไม่สามารถสร้างสามเหลี่ยมได้!")
        return
    s = (a + b + c) / 2          # สูตร Heron's formula
    area = math.sqrt(s * (s-a) * (s-b) * (s-c))
    perimeter = a + b + c
    print_result("สามเหลี่ยม", area, perimeter,
                 {"  ด้านที่ 1": f"{a:.2f}", "  ด้านที่ 2": f"{b:.2f}", "  ด้านที่ 3": f"{c:.2f}"})
    history.append(f"สามเหลี่ยม ({a},{b},{c}) → พื้นที่={area:.2f}, รอบวง={perimeter:.2f}")

def show_history():
    print("\n📋 ประวัติการคำนวณ")
    print("-" * 45)
    if not history:
        print("  (ยังไม่มีประวัติ)")
    else:
        for i, record in enumerate(history, 1):
            print(f"  {i}. {record}")
    print("-" * 45)

# ===== โปรแกรมหลัก =====
print_header()

while True:
    print_menu()
    choice = input("เลือกเมนู (1-5): ").strip()

    if choice == "1":
        calc_rectangle()
    elif choice == "2":
        calc_circle()
    elif choice == "3":
        calc_triangle()
    elif choice == "4":
        show_history()
    elif choice == "5":
        print("\n👋 ขอบคุณที่ใช้งาน! สวัสดี\n")
        break
    else:
        print("  ⚠️  กรุณาเลือก 1-5 เท่านั้น")