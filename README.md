# CGPA Tracker

A command-line GPA and CGPA calculator written in Python.

Enter your courses semester by semester. The program prints a report for each semester, then your overall CGPA and degree class.

## Features

- Any number of semesters (1 to 8), each with 1 to 15 courses
- Converts scores to letter grades and grade points using a plus/minus scale
- Credit-weighted GPA for each semester and an overall CGPA, rounded to 2 decimal places
- Degree class label based on the CGPA
- Aligned report table for every semester
- Validates every input and re-asks instead of crashing

## Grading scale

| Score  | Grade | Grade points |
| ------ | ----- | ------------ |
| 80-100 | A     | 4.0          |
| 75-79  | B+    | 3.5          |
| 70-74  | B     | 3.0          |
| 65-69  | C+    | 2.5          |
| 60-64  | C     | 2.0          |
| 55-59  | D+    | 1.5          |
| 50-54  | D     | 1.0          |
| 0-49   | F     | 0.0          |

To use a different scale, edit `GRADE_POINTS` and `score_to_grade` in `cgpa.py`.

## Degree classes

| CGPA at or above | Class              |
| ---------------- | ------------------ |
| 3.6              | First Class        |
| 3.0              | Second Class Upper |
| 2.5              | Second Class Lower |
| 2.0              | Third Class        |
| 1.0              | Pass               |
| below 1.0        | Fail               |

Each class runs from its threshold up to the next one, so no CGPA falls between two classes. These thresholds are a common scale. Check them against your own institution's rules and edit `get_class` in `cgpa.py` if they differ.

## How GPA and CGPA are calculated

```
GPA = sum(grade points x credit hours) / sum(credit hours)
```

Each course is weighted by its credit hours, so a 4-credit course counts more than a 2-credit one.

The CGPA uses the same formula over every course from every semester. It is not the average of the semester GPAs, because a semester with more credits should count for more.

Worked example using the sample below:

```
Level 100 Sem 1:  (3 x 4.0 + 3 x 3.0 + 2 x 3.5) / 8      = 28 / 8     = 3.50
Level 100 Sem 2:  (4 x 2.5 + 3 x 1.5) / 7                = 14.5 / 7   = 2.07
CGPA:             (28 + 14.5) / (8 + 7)                  = 42.5 / 15  = 2.83
```

Averaging the two semester GPAs would wrongly give 2.79.

## Requirements

- Python 3.6 or newer
- No external packages

## How to run

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/cgpa-tracker.git
   cd cgpa-tracker
   ```

2. Run the program:

   ```bash
   python cgpa.py
   ```

   On macOS or Linux, use `python3 cgpa.py` if `python` isn't found.

3. Follow the prompts: enter the number of semesters, then each semester's name and courses (name, credit hours and score).

## Sample output

```text
Number of Semesters: 2
Name of the semester: Level 100 Sem 1
------ Level 100 Sem 1 ------
Total number of courses taken: 3
Name of the course: Introduction to AI
Course Credit: 3
Scores: 85
Name of the course: Calculus I
Course Credit: 3
Scores: 72
Name of the course: Communication Skills
Course Credit: 2
Scores: 76
Name of the semester: Level 100 Sem 2
------ Level 100 Sem 2 ------
Total number of courses taken: 2
Name of the course: Intro to Programming
Course Credit: 4
Scores: 66
Name of the course: Linear Algebra
Course Credit: 3
Scores: 58

=== Level 100 Sem 1 ===
Course Name               Credits  Score  Grade   Point
-------------------------------------------------------
Introduction to AI              3     85      A     4.0
Calculus I                      3     72      B     3.0
Communication Skills            2     76     B+     3.5
-------------------------------------------------------
Total credits                   8
GPA                          3.50

=== Level 100 Sem 2 ===
Course Name               Credits  Score  Grade   Point
-------------------------------------------------------
Intro to Programming            4     66     C+     2.5
Linear Algebra                  3     58     D+     1.5
-------------------------------------------------------
Total credits                   7
GPA                          2.07

=== Overall ===
CGPA : 2.83
Class: Second Class Lower
```

### Input validation

Invalid input is rejected and the question is asked again. Semester names must not be empty or repeated. This excerpt shows the prompts only; the reports and overall result then print as above.

```text
Number of Semesters: 0
Enter a whole number from 1 to 8
Number of Semesters: 2
Name of the semester:
Enter a valid name to continue
Name of the semester: Sem 1
------ Sem 1 ------
Total number of courses taken: 1
Name of the course: Physics
Course Credit: 9
Enter a whole number from 1 to 6
Course Credit: 4
Scores: 105
Enter a whole number from 0 to 100
Scores: 88
Name of the semester: Sem 1
This name already exists
Name of the semester: Sem 2
------ Sem 2 ------
Total number of courses taken: 1
Name of the course: Chemistry
Course Credit: 3
Scores: 61
...
```

## Input rules

| Input               | Accepted values                                         |
| ------------------- | ------------------------------------------------------- |
| Number of semesters | Whole number from 1 to 8                                |
| Semester name       | Not empty and not already used (end spaces are removed) |
| Number of courses   | Whole number from 1 to 15                               |
| Course credit       | Whole number from 1 to 6                                |
| Score               | Whole number from 0 to 100                              |

## Project structure

```
cgpa-tracker/
├── cgpa.py      # all program logic
└── README.md
```

## Versions

- **v1.0**: GPA calculator for a single set of courses
- **v2.0**: Multiple semesters, overall CGPA and degree class

## Known limitations

- Course names longer than 25 characters push the report columns out of line.
- Scores must be whole numbers (no decimals).
- Data is not saved between runs.
- The degree class thresholds may differ from your institution's.

## Roadmap

- [x] Collect courses and calculate GPA
- [x] Formatted report with totals
- [x] Input validation
- [x] Multiple semesters and overall CGPA
- [x] Degree class labels
- [ ] Save and load data with JSON
- [ ] Web interface with Flask, HTML and CSS
