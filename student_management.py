students=[]
try: 
    with open("students.txt", "r") as file:
        for line in file:
          #split the line by comma and store the values in variables
          student_data = line.strip().split(",")
          rollno=int(student_data[0])
          name=student_data[1]
          cgpa=float(student_data[2])
          #dictionary to store student data
          student={"rollno":rollno,"name":name,"cgpa":cgpa}
          students.append(student)
except FileNotFoundError:
    print("File not found.")

def save_students():
    with open("students.txt", "w") as file:
        for student in students:
            #write the student data to the file in the format rollno,name,cgpa
            line = str(student["rollno"]) + "," + student["name"] + "," + str(student["cgpa"]) + "\n"
            file.write(line)
def add_student():
    rollno=int(input("Enter roll number: "))
    found=False
    for student in students:
        if student["rollno"]==rollno:
            found=True
            break
    if found == True:
       print("Roll number already exists!")
    else:
       name=input("Enter name: ")
       cgpa=float(input("Enter CGPA: "))
#update the student data in the dictionary
       student={"rollno":rollno,"name":name,"cgpa":cgpa}
#adding the student to the list of students
       students.append(student)
#calling the save_students function to save the student data to the file
       save_students()
       print("Student added successfully.")

def display_student():
    #check if the list of students is empty or not
    if len(students) == 0:
        print("Records not found")
    else:
        for student in students:
            #display the student data in the format Roll Number: rollno, Name: name, CGPA: cgpa
            print(f"Roll Number: {student['rollno']}, Name: {student['name']}, CGPA: {student['cgpa']}")


def search_student():
    rollno=int(input("Enter roll number to search: "))
    found=False
    for student in students:
        if student["rollno"]==rollno:
            found=True
            print(f"Roll Number: {student['rollno']}, Name: {student['name']}, CGPA: {student['cgpa']}")
            break
    if not found:
        print("Student not found.")

def update_student():
    rollno=int(input("enter rollno of the student to update:"))
    found=False
    for student in students:
        if student["rollno"]==rollno:
            found=True
            print(f"Roll Number: {student['rollno']}, Name: {student['name']}, CGPA: {student['cgpa']}")
            name=input("Enter new name:")
            cgpa=float(input("Enter new CGPA:"))
            student["name"]=name
            student["cgpa"]=cgpa
            save_students()
    if found == False:
        print("Student not found.")

def delete_student():
    global students
    rollno = int(input("Enter roll number to delete: "))
    new_students = []
    for student in students:
        if student["rollno"] != rollno:
            new_students.append(student)
    students=new_students
    save_students()
    print("Student deleted successfully.")


def sort_by_gpa():
    #loop to iterate through the list of students
    for i in range(len(students)):
       #loop to check if the current student has a lower GPA than the next student
       for j in range(len(students)-1):
           if students[j]["cgpa"]< students[j+1]["cgpa"]:
               #swap the students
               students[j], students[j+1] = students[j+1], students[j]
    display_student()




while True:
    print("1. Add student")
    print("2. Display student")
    print("3. Search student")
    print("4. Update student")
    print("5. Delete student")
    print("6. Sort by GPA")
    print("7. Exit")
    choice = input("Enter your choice: ")
    if choice=='1':
        add_student()
    elif choice=='2':
        display_student()
    elif choice=='3':
        search_student()
    elif choice=='4':
        update_student()
    elif choice=='5':
        delete_student()
    elif choice=='6':
        sort_by_gpa()
    elif choice=='7':
        print("EXIT")
        break
    else:
        print("Invalid choice. Please try again.")


