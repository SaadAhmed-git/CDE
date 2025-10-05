# file = open("E:\CDE\student_records.txt","r")
# content = file.read()
# file.close()

# print(content)



# filename = "E:\CDE\student_records.txt"

# try:
#     with open(filename, "r") as f:
#         for line in f:
#             print(line.strip())
# except FileNotFoundError:
#     print(f"Error: The file '{filename}' was not found.")

myfile = "E:\CDE\student_records.txt" 

try:
    file = open(myfile, "r")

    total = 0      
    count = 0      

    for line in file:
        name_grade = line.split(",")   # split name & grade
        name = name_grade[0]
        grade = name_grade[1].strip()

        # only add if it's a number
        if grade.isdigit():
            grade_value = int(grade)
            total += grade_value
            count += 1
        else:
            print(name, "has an grade:", grade)

    file.close()

    if count > 0:
        average = total / count
        print("\nAverage grade is:", average)
    else:
        print("No grades found.")

except FileNotFoundError:
    print("File not found. Please check.")
