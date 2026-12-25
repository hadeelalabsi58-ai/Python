import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("students.json")
PASS_MARK = 50


def load_students():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("تعذر قراءة ملف البيانات. سيتم البدء بقائمة فارغة.")
        return []


def save_students(students):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=4)


def calculate_results(grades):
    total = sum(grades.values())
    average = total / len(grades) if grades else 0
    if average >= 90:
        evaluation = "ممتاز"
    elif average >= 80:
        evaluation = "جيد جداً"
    elif average >= 70:
        evaluation = "جيد"
    elif average >= 60:
        evaluation = "مقبول"
    elif average >= PASS_MARK:
        evaluation = "ضعيف"
    else:
        evaluation = "راسب"
    status = "ناجح" if average >= PASS_MARK else "راسب"
    return total, average, evaluation, status


def print_student(student):
    total, average, evaluation, status = calculate_results(student["grades"])
    print("\n" + "-" * 45)
    print(f"رقم الطالب: {student['id']}")
    print(f"اسم الطالب: {student['name']}")
    print("الدرجات:")
    for subject, mark in student["grades"].items():
        print(f"  - {subject}: {mark}")
    print(f"المجموع: {total:g}")
    print(f"المتوسط الحسابي: {average:.2f}")
    print(f"التقدير الأكاديمي: {evaluation}")
    print(f"الحالة: {status}")
    print("-" * 45)


def read_grades(existing=None):
    grades = dict(existing or {})
    while True:
        subject = input("اسم المادة (اتركه فارغاً للانتهاء): ").strip()
        if not subject:
            break
        raw_mark = input(f"درجة مادة {subject} من 100: ").strip()
        try:
            mark = float(raw_mark)
            if not 0 <= mark <= 100:
                print("يجب أن تكون الدرجة بين 0 و100.")
                continue
        except ValueError:
            print("الرجاء إدخال درجة رقمية صحيحة.")
            continue
        grades[subject] = mark
    return grades


def add_student(students):
    student_id = input("أدخل رقم الطالب: ").strip()
    if not student_id:
        print("رقم الطالب مطلوب.")
        return
    if any(student["id"] == student_id for student in students):
        print("رقم الطالب موجود مسبقاً.")
        return
    name = input("أدخل اسم الطالب: ").strip()
    if not name:
        print("اسم الطالب مطلوب.")
        return
    grades = read_grades()
    if not grades:
        print("يجب تسجيل درجة مادة واحدة على الأقل.")
        return
    students.append({"id": student_id, "name": name, "grades": grades})
    save_students(students)
    print("تمت إضافة بيانات الطالب بنجاح.")


def display_students(students):
    if not students:
        print("لا توجد بيانات طلاب.")
        return
    for student in students:
        print_student(student)


def search_student(students):
    query = input("أدخل رقم الطالب أو اسمه للبحث: ").strip().casefold()
    matches = [
        student for student in students
        if query == student["id"].casefold() or query in student["name"].casefold()
    ]
    if not matches:
        print("لم يتم العثور على طالب مطابق.")
        return
    for student in matches:
        print_student(student)


def edit_student(students):
    student_id = input("أدخل رقم الطالب المراد تعديله: ").strip()
    student = next((item for item in students if item["id"] == student_id), None)
    if student is None:
        print("الطالب غير موجود.")
        return
    print("اترك الاسم فارغاً للإبقاء على الاسم الحالي.")
    new_name = input(f"الاسم الحالي ({student['name']}): ").strip()
    if new_name:
        student["name"] = new_name
    print("أدخل الدرجات الجديدة. اترك اسم المادة فارغاً للاحتفاظ بالدرجات الحالية.")
    student["grades"] = read_grades(student["grades"])
    save_students(students)
    print("تم تعديل بيانات الطالب بنجاح.")


def delete_student(students):
    student_id = input("أدخل رقم الطالب المراد حذفه: ").strip()
    student = next((item for item in students if item["id"] == student_id), None)
    if student is None:
        print("الطالب غير موجود.")
        return
    confirm = input(f"هل تريد حذف الطالب {student['name']}؟ (نعم/لا): ").strip()
    if confirm == "نعم":
        students.remove(student)
        save_students(students)
        print("تم حذف بيانات الطالب.")
    else:
        print("تم إلغاء عملية الحذف.")


def show_menu():
    print("""
========== نظام إدارة درجات الطلاب ==========
1. إضافة طالب ودرجاته
2. عرض جميع الطلاب ودرجاتهم
3. البحث عن طالب
4. تعديل بيانات طالب ودرجاته
5. حذف طالب
0. خروج
=============================================
""")


def main():
    students = load_students()
    while True:
        show_menu()
        choice = input("اختر العملية: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            edit_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "0":
            save_students(students)
            print("تم حفظ البيانات. إلى اللقاء.")
            break
        else:
            print("اختيار غير صحيح، حاول مرة أخرى.")


if __name__ == "__main__":
    main()
