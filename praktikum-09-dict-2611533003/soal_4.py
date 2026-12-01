class_list = input("Class list: ").split()
submitted = set(input("Submitted: ").split())

not_submitted = set(class_list) - submitted

print("Submitted:", len(submitted), "students")
print("Not submitted:", len(not_submitted), "students")

for number in class_list:
    if number not in submitted:
        print(number)