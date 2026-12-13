# Declaration and Dynamic Binding
student_id = 10482              # int
gpa = 3.84                      # float
course_code = "CS101"           # str
is_enrolled = True              # bool

# Dynamic Rebinding
variable_demo = 42
variable_demo = "Reassigned to string"

# Standard Stream Input and Explicit Type Casting
user_input = input("Enter current course unit credits: ")
credit_units = int(user_input)   # Explicit conversion: str -> int

# String Formatting via F-Strings
total_workload_hours = credit_units * 3.5

summary = f"Course: {course_code} | Credits: {credit_units} | Est. Hours: {total_workload_hours:.1f}"
print(summary)