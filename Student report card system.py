student_added = False
names = []
rollnos = []
ages = []
maths_marks = []
science_marks = []
english_marks = []

def add_stud():
    global name, rollno, age, maths, science, english, student_added
    name = input("Enter student name: ")
    rollno = int(input("Enter roll number: "))

    if rollno in rollnos:
        print("\nThis roll number already exists! Please use a unique roll number.\n")
        return

    age = int(input("Enter age: "))
    maths = int(input("Enter marks for Math: "))
    science = int(input("Enter marks for Science: "))
    english = int(input("Enter marks for English: "))
    student_added = True

    names.append(name)
    rollnos.append(rollno)
    ages.append(age)
    maths_marks.append(maths)
    science_marks.append(science)
    english_marks.append(english)

    print("\nStudent added successfully!\n")


def view_stud():
    choice = int(input("Enter student roll number: "))

    if(choice in rollnos):
        
        i = rollnos.index(choice)

        print("\n=== Student Details ===")
        print("Name: ", names[i])
        print("Roll no: ", rollnos[i])
        print("Age: ", ages[i])
        print("Marks in Maths: ", maths_marks[i])
        print("Marks in Science: ", science_marks[i])
        print("Marks in English: ", english_marks[i])
        print()
    else:
        print("\nStudent roll number not found!\n")

def report_card():
    choice = int(input("Enter student roll number: "))

    if(choice in rollnos):
        i = rollnos.index(choice)
        maths = maths_marks[i]
        science = science_marks[i]
        english = english_marks[i]

        total = maths + science + english
        avg = total / 3

        print(f"\n=== Report Card for {names[i]} ===")
        print(f"Total Marks: {total}")
        print("Average Marks: ", round(avg, 2))

        if avg >= 90:
            print("Grade A")
        elif avg >= 80:
            print("Grade B")
        elif avg >= 70:
            print("Grade C")
        elif avg >= 60:
            print("Grade D")
        else:
            print("Grade F")
        print()
    else:
        print("\nStudent roll number not found!\n")

def list_stud():
    print("==== All Students ====")
    for i in range(len(rollnos)):
        print(f"Name: {names[i]}, rollno: {rollnos[i]}")
        


# Main menu loop
while True: 
    print("\n====== Student Report Card System ======")
    print("1. Add Student")
    print("2. View Student")
    print("3. Report Card")
    print("4. List Students")
    print("5. Exit\n")

    choice = input("Enter your Choice: ")

    if choice == "1":
        add_stud()
        print()

    elif choice == "2":
        if student_added:
            view_stud()
        else:
            print("\nPlease add a student first!\n")
        print()

    elif choice == "3":
        if student_added:
            report_card()
        else: 
            print("\nPlease add a student first!\n")
        print()

    elif choice == "4":
        if student_added:
            list_stud()
        else: 
            print("\nPlease add a student first!\n")
        print()
    elif choice == "5":
        break

    else:
        print("\nEnter a valid choice!\n")
