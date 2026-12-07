
fileName = "exam_records.txt"


def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return

    try:
        with open(fileName, "r", encoding="utf-8") as file:
            records = file.readlines()
    except FileNotFoundError:
        records = []
    except OSError as error:
        print("Unable to read records:", error)
        return

    for record in records:
        saved_name = record.strip().split("|", 1)[0]

        if saved_name.lower() == name.lower():
            print("This student already exists.")
            return

    try:
        number_of_courses = int(input("Enter number of courses: "))

        if number_of_courses <= 0:
            print("Number of courses must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid whole number.")
        return

    courses = []
    scores = []

    for i in range(number_of_courses):
        course = input(f"Enter course {i + 1} name: ").strip()

        if not course or "|" in course or "," in course or ":" in course:
            print("Invalid course name. Try again.")
            return

        for existing_course in courses:
            if existing_course.lower() == course.lower():
                print("You cannot enter the same course twice.")
                return

        while True:
            try:
                score = float(input(f"Enter score for {course} (0-100): "))

                if score < 0 or score > 100:
                    print("Error: Score must be between 0 and 100.")
                    continue

                break

            except ValueError:
                print("Invalid score. Enter a number.")

        courses.append(course)
        scores.append(score)

    total = sum(scores)
    average = total / len(scores)

    course_records = []

    for i in range(len(courses)):
        course_records.append(f"{courses[i]}:{scores[i]}")

    course_data = ",".join(course_records)

    try:
        with open(fileName, "a", encoding="utf-8") as file:
            file.write(
                f"{name}|{course_data}|{total:.2f}|{average:.2f}\n"
            )

        print("Student record saved successfully.")

    except OSError as error:
        print("Unable to save record:", error)


def view_students():
    try:
        with open(fileName, "r", encoding="utf-8") as file:
            records = file.readlines()

        if not records:
            print("No student records found.")
            return

        print("\n====== ALL STUDENT RECORDS ===")

        results = []

        for record in records:
            try:
                name, course_data, total, average = record.strip().split("|")

                total = float(total)
                average = float(average)

                results.append((name, course_data, total, average))

            except ValueError:
                print("Skipping an invalid student record.")

        results.sort(key=lambda student: student[2], reverse=True)

        for position, student in enumerate(results, start=1):
            name, course_data, total, average = student

            print(f"\nStudent: {name}")
            print("Courses and scores:")

            for course_record in course_data.split(","):
                course, score = course_record.rsplit(":", 1)
                print(f"  {course}: {score}")

            print(f"Total score: {total:.2f}")
            print(f"Average score: {average:.2f}")
            print(f"Position: {position}")
            print("----------------------------------")

    except FileNotFoundError:
        print("No records found. Add a student first.")

    except OSError as error:
        print("Unable to read records:", error)


def search_student():
    name = input("Enter the student name to search for: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return

    try:
        with open(fileName, "r", encoding="utf-8") as file:
            records = file.readlines()

        results = []

        for record in records:
            try:
                saved_name, course_data, total, average = (
                    record.strip().split("|")
                )

                results.append(
                    (saved_name, course_data, float(total), float(average))
                )

            except ValueError:
                continue

        results.sort(key=lambda student: student[2], reverse=True)

        for position, student in enumerate(results, start=1):
            saved_name, course_data, total, average = student

            if saved_name.lower() == name.lower():
                print("\n== STUDENT RESULT ==========")
                print(f"Student: {saved_name}")

                for course_record in course_data.split(","):
                    course, score = course_record.rsplit(":", 1)
                    print(f"{course}: {score}")

                print(f"Total score: {total:.2f}")
                print(f"Average score: {average:.2f}")
                print(f"Position: {position}")
                return

        print("Student record not found.")

    except FileNotFoundError:
        print("No records found. Add a student first.")

    except OSError as error:
        print("Unable to read records:", error)


def print_results():
    view_students()


while True:
    print("\n========== EXAM MANAGEMENT SYSTEM ==========")
    print("1. Add student record")
    print("2. View all student records")
    print("3. Search for a student's record")
    print("4. Print results")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        print_results()

    elif choice == "5":
        print("Exam Management System closed.")
        break

    else:
        print("Invalid choice. Select an option from 1 to 5.")
