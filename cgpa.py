# Rules for GPA Calculation
# Scores are 0 to 100.
# Credits are whole numbers above 0.
# The scale is A 80+, B+ 75 to 79, B 70 to 74, C+ 65 to 69, C 60 to 64, D+ 55 to 59, D 50 to 54, below 50, mapped to 4, 3.5, 3, 2.5, 2, 1.5, 1, 0. This matches your earlier grade exercise.
# CGPA scale 3.6+ maps to first class, 3.0 to 3.5 maps to second class upper, 2.5 to 2.9 maps to second class lower, 2.0 to 2.4 maps to third class, 1.0 to 1.5 maps to pass. 
# CGPA is rounded to 2 decimal places.

GRADE_POINTS = {"A": 4.0, "B+": 3.5, "B": 3.0, "C+": 2.5, "C": 2.0, "D+": 1.5, "D": 1.0, "F": 0.0}

def score_to_grade(score):
    if 80 <= score <= 100:
        return "A"
    elif 75 <= score <= 79:
        return "B+"
    elif 70 <= score <= 74:
        return "B"
    elif 65 <= score <= 69:
        return "C+"
    elif 60 <= score <= 64:
        return "C"
    elif 55 <= score <= 59:
        return "D+"
    elif 50 <= score <= 54:
        return "D"
    elif 0 <= score <= 49:
        return "F"
    else :
        return "Score not Accepted"

def get_whole_numbers(prompt, low, high):
    while True:
        text = input(prompt)
        if text.isdigit() and low <= int(text) <= high:
            return int(text)
        print(f"Enter a whole number from {low} to {high}")

def get_course():
    name = input("Name of the course: ")
    credit = get_whole_numbers("Course Credit: ", 1, 6)
    score = get_whole_numbers("Scores: ", 0, 100)
    return {"Course Name": name, "Course Credit": credit, "Score": score}

def get_all_courses():
    total = get_whole_numbers("Total number of courses taken: ", 1, 15)
    courses = []
    for number in range(total):
        courses.append(get_course())
    return courses

def calculate_gpa(courses):
    total_credit = 0
    total_grade_point = 0
    for i in courses:
        grade = score_to_grade(i["Score"])
        grade_point = GRADE_POINTS[grade]
        total_credit += i["Course Credit"]
        total_grade_point += grade_point * i["Course Credit"]
    if total_credit == 0:
        return 0.00
    gpa = total_grade_point / total_credit
    return round(gpa, 2)



def show_report(courses):
    print(f"{'Course Name':<25}{'Credits':>8}{'Score':>7}{'Grade':>7}{'Point':>8}")
    print("-" * 55)

    total_credits = 0
    for course in courses:
        grade = score_to_grade(course["Score"])
        grade_point = GRADE_POINTS[grade]
        print(f"{course['Course Name']:<25}{course['Course Credit']:>8}{course['Score']:>7}{grade:>7}{grade_point:>8.1f}")
        total_credits += course["Course Credit"]

    print("-" * 55)
    print(f"{'Total credits':<25}{total_credits:>8}")
    print(f"{'GPA':<25}{calculate_gpa(courses):>8.2f}")


def main():
    courses = get_all_courses()
    show_report(courses)

main()

