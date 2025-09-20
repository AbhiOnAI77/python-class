### Enhanced Student Grade & Fee Tracker
### Identifiers - Variables - Operators - Control Statements - Strings

print("="*50)
print("    Enhanced Student Grade & Fee Tracker    ")
print("="*50)

# ---------------- Student ID ----------------
student_id_valid = False
while not student_id_valid:
    student_id = input("Enter student ID: ")

    if student_id.isdigit():
        student_id = int(student_id)
        if student_id > 0:   # only positive non-zero
            student_id_valid = True
        else:
            print("Please enter a number greater than 0")
    else:
        print("Enter numbers only as ID")

formatted_id = f"EDIFY-{student_id}"
print("Formatted Student ID:", formatted_id)

# ---------------- Student Name ----------------
student_name_valid = False
while not student_name_valid:
    student_name = input("Enter your name: ").strip().title()

    if not student_name.replace(" ", "").isalpha():
        print("Name should contain alphabets only")
    elif len(student_name.replace(" ", "")) < 3:
        print("Name should be at least 3 characters")
    else:
        student_name_valid = True

print("Formatted Student Name:", student_name)

# ---------------- Email Generation ----------------
first_name = student_name.split()[0].lower()
student_email = f"{first_name}.{student_id}@edify.edu"
print("Generated University Email:", student_email)

# ---------------- Course Fee ----------------
course_fee_valid = False
while not course_fee_valid:
    course_fee = input("Enter base course fee: ")

    if course_fee.isdigit() and int(course_fee) > 0:
        course_fee = int(course_fee)
        course_fee_valid = True
    else:
        print("Course fee should be a positive number")

coupon = input("Enter coupon code (if any): ").strip().upper()
discount = 5000 if coupon == "PROMO" else 0
final_fee = course_fee - discount
print("Final Course Fee:", final_fee)

# ---------------- Subject Score ----------------
score_valid = False
while not score_valid:
    score = input("Enter subject score (0-100): ")

    if score.isdigit():
        score = int(score)
        if 0 <= score <= 100:
            score_valid = True
        else:
            print("Score should be between 0 and 100")
    else:
        print("Enter only numbers for score")

print("Subject Score:", score)

print("="*50)
print("Registration Complete!")
print("="*50)
