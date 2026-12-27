# CGPA Tracker

A command-line GPA calculator written in Python, being built up into a full CGPA tracker.

You enter your courses (name, credit hours and score), and the program converts each score to a letter grade and grade points, prints a formatted report, and calculates your credit-weighted GPA.

## Features

- Collects any number of courses (1 to 15) in one run
- Converts scores to letter grades and grade points using a plus/minus scale
- Calculates a credit-weighted GPA, rounded to 2 decimal places
- Prints an aligned report table with totals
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

## How GPA is calculated

```
GPA = sum(grade points x credit hours) / sum(credit hours)
```

Each course is weighted by its credit hours, so a 4-credit course counts more than a 2-credit one.

Worked example using the sample below:

```
(3 x 4.0 + 3 x 3.0 + 2 x 3.5 + 4 x 2.5) / 12 = 38 / 12 = 3.17
```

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

3. Follow the prompts: enter the number of courses, then each course's name, credit hours and score.

## Sample output

```text
Total number of courses taken: 4
Name of the course: Introduction to AI
Course Credit: 3
Scores: 85
Name of the course: Calculus I
Course Credit: 3
Scores: 72
Name of the course: Communication Skills
Course Credit: 2
Scores: 76
Name of the course: Intro to Programming
Course Credit: 4
Scores: 66
Course Name               Credits  Score  Grade   Point
-------------------------------------------------------
Introduction to AI              3     85      A     4.0
Calculus I                      3     72      B     3.0
Communication Skills            2     76     B+     3.5
Intro to Programming            4     66     C+     2.5
-------------------------------------------------------
Total credits                  12
GPA                          3.17
```

### Input validation

Invalid input is rejected and the question is asked again:

```text
Total number of courses taken: 0
Enter a whole number from 1 to 15
Total number of courses taken: 1
Name of the course: Physics
Course Credit: 9
Enter a whole number from 1 to 6
Course Credit: 4
Scores: 105
Enter a whole number from 0 to 100
Scores: 88
Course Name               Credits  Score  Grade   Point
-------------------------------------------------------
Physics                         4     88      A     4.0
-------------------------------------------------------
Total credits                   4
GPA                          4.00
```

## Input rules

| Input             | Accepted values            |
| ----------------- | -------------------------- |
| Number of courses | Whole number from 1 to 15  |
| Course credit     | Whole number from 1 to 6   |
| Score             | Whole number from 0 to 100 |

## Project structure

```
cgpa-tracker/
├── cgpa.py      # all program logic
└── README.md
```

## Known limitations

- Course names longer than 25 characters push the report columns out of line.
- Scores must be whole numbers (no decimals).
- Data is not saved between runs.

## Roadmap

- [x] Collect courses and calculate GPA
- [x] Formatted report with totals
- [x] Input validation
- [ ] Multiple semesters and overall CGPA
- [ ] Degree class labels (first class, second class upper, and so on)
- [ ] Save and load data with JSON
- [ ] Web interface with Flask, HTML and CSS
