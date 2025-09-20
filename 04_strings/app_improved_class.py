## Improved Application _ 12 _ Sept. _ 2025

### Enhanced Student Grade & Fee Tracker
### Identifiers - Variables - Operators - Control Statements - Strings

print("="*50)
print("    Enhanced Student Grade & Fee Tracker    ")
print("="*50)

# Student ID
student_id_valid = False
while not student_id_valid:
    student_id = input("Enter student ID: ")
    # check for negative numbers
    if student_id.startswith("-") and student_id[1:].isdigit():
        print("Please enter positive number for ID")
    # check for digits only above 0
    elif student_id.isdigit():
        student_id = int(student_id)
        if student_id > 0:
            student_id_valid = True
        else:
            print("Please enter non-zero value for ID")
    else:
        print("Enter numbers only as ID")

# Format ID as EDIFY-ID
formatted_id = "EDIFY" + str(student_id)
print(formatted_id)

# Student Name
student_name_valid = False
while not student_name_valid: 
    student_name = input("Enter your name: ")
    # remove any spaces at beginning and ending - and capitalize the first letter of each word
    student_name = student_name.strip().title()
    print(student_name)
    # validate given name
    name_check = student_name.replace(" ", "")  # remove spaces in between names
    
    # is name alphabet only and also at least 3 characters
    if name_check.isalpha() and len(student_name) >= 3: 
        student_name_valid = True
        print("Welcome: " + student_name)
    else:
        if not name_check.isalpha():
            print("Name should contain only alphabets")
        elif len(student_name) < 3:
            print("Name should contain at least 3 characters")

# System-generated Email 
# ravi.101@edify.edu 
name_parts = student_name.split()  # splits based on space
first_name = name_parts[0].lower()
student_email = first_name + "." + str(student_id) + "@edify.edu"
print("Your Email: " + student_email)

# course fee validation & calculation 
base_course_fee_valid = False
while not base_course_fee_valid: 
    base_course_fee = input("Enter course fee: ")
    if base_course_fee.isdigit(): 
        base_course_fee = int(base_course_fee) 
        if base_course_fee > 0: 
            base_course_fee_valid = True
        else:
            print("Enter positive number for fee")
    else:
        print("Course fee can be only numbers")

discount = 0
coupon = input("Enter coupon code (if any): ").strip().upper()

# if "PROMO" in coupon: - operators approach
if "PROMO" in coupon:
    discount = 5000

final_fee = base_course_fee - discount
print(f"Actual Fee: {base_course_fee}")
print(f"Discount Applied: {discount}")
print(f"Fee to Pay: {final_fee}")
