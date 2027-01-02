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
    
def score_to_cwa_grade(score):
    if 80 <= score <= 100:
        return "A"
    elif 70 <= score <= 79.9:
        return "B"
    elif 60 <= score <= 69.9:
        return "C"
    elif 50 <= score <= 59.9:
        return "D"
    elif 0 <= score <= 49.9:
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
    for _ in range(total):
        courses.append(get_course())
    return courses

def get_all_semesters():
    semesters = {}
    total = get_whole_numbers("Number of Semesters: ", 1, 8)
    for _ in range(total):
        while True:
            semester_name = input("Name of the semester: ").strip()
            if semester_name == "":
                print("Enter a valid name to continue")
            elif semester_name in semesters:
                print("This name already exists")
            else:
                break
        print(f"------ {semester_name} ------")
        semesters[semester_name] = get_all_courses()
    return semesters

def calculate_gpa(courses):
    total_credit = 0
    total_grade_point = 0
    for course in courses:
        grade = score_to_grade(course["Score"])
        grade_point = GRADE_POINTS[grade]
        total_credit += course["Course Credit"]
        total_grade_point += grade_point * course["Course Credit"]
    if total_credit == 0:
        return 0.00
    gpa = total_grade_point / total_credit
    return round(gpa, 2)

def flatten_courses(semesters):
    all_courses = []
    for semester_courses in semesters.values():
        all_courses.extend(semester_courses)
    return all_courses

def calculate_cgpa(semesters): 
    return calculate_gpa(flatten_courses(semesters))

def calculate_cwa(courses): 
    total_credit = 0
    total_weighted_score = 0
    for course in courses:
        total_credit += course["Course Credit"]
        total_weighted_score += course["Score"] * course["Course Credit"]
    if total_credit == 0:
        return 0.00
    cwa = total_weighted_score / total_credit
    return round(cwa, 2)

def get_class(cgpa):
    if cgpa >= 3.6:
        return "First Class"
    elif cgpa >= 3.0:
        return "Second Class Upper"
    elif cgpa >= 2.5:
        return "Second Class Lower"
    elif cgpa >= 2.0:
        return "Third Class"
    elif cgpa >= 1.0:
        return "Pass"
    
def get_cwa_class(cwa): 
    if 80 <= cwa <= 100:
        return "First Class"
    elif 70 <= cwa <= 79.99:
        return "Second Class Upper"
    elif 60 <= cwa <= 69.99:
        return "Second Class Lower"
    elif 50 <= cwa <= 59.99:
        return "Pass"
    elif cwa < 50:
        return "Fail"
    
def show_report(courses): 
    print(f"{'Course Name':<25}{'Credits':>9}{'Mark (%)':>10}{'Grade':>7}{'Point':>8}")
    print("-" * 55)
    total_credits = 0
    for course in courses:
        grade = score_to_grade(course["Score"])
        grade_point = GRADE_POINTS[grade]
        print(f"{course['Course Name']:<25}{course['Course Credit']:>9}{course['Score']:>10}{grade:>7}{grade_point:>8.1f}")
        total_credits += course["Course Credit"]

    print("-" * 55)
    print(f"{'Total credits':<25}{total_credits:>8}")
    print(f"{'GPA':<25}{calculate_gpa(courses):>8.2f}")

def show_cwa_report(courses):
    print(f"{'Course Name':<25}{'Credits':>9}{'Mark (%)':>10}{'Grade':>7}{'Weighted Mark':>15}")
    print("-" * 66)
    total_credits = 0
    total_weighted = 0
    for course in courses:
        grade = score_to_cwa_grade(course["Score"])
        total_credits += course["Course Credit"]
        weighted = course["Course Credit"] * course["Score"]
        total_weighted += weighted
        print(f"{course['Course Name']:<25}{course['Course Credit']:>9}{course['Score']:>10}{grade:>7}{weighted:>15}")

    print("-" * 66)
    print(f"{'Total credits':<25}{total_credits:>9}")
    print(f"{'CWA':<25}{calculate_cwa(courses):>12.2f}")

def main():
    semesters = get_all_semesters()
    for name, courses in semesters.items():
        print(f"\n=== {name} ===")
        show_report(courses)
    cgpa = calculate_cgpa(semesters)
    print("\n=== Overall ===")
    print(f"CGPA : {cgpa:.2f}")
    print(f"Class: {get_class(cgpa)}")

main()