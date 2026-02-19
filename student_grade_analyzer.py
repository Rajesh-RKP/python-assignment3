
# Task 1: Process the Scores

def process_scores(students):

  """

  Calculates the average score for each student.

  Returns a dictionary in the format { name: average_score }.

  """

  averages = {}

  for name, scores in students.items():

    if scores: # Ensures we don't divide by zero if a student has no scores

      avg = sum(scores) / len(scores)

      averages[name] = round(avg, 2)

    else:

      averages[name] = 0.00

  return averages


# Task 2: Classify the Grades

def classify_grades(averages):

  """

  Assigns a letter grade to each student based on their average.

  Returns a dictionary in the format { name: (average, grade) }.

  """

  # Grading thresholds defined INSIDE the function as requested

  threshold_a = 90

  threshold_b = 75

  threshold_c = 60

  classified = {}

  for name, avg in averages.items():

    if avg >= threshold_a:

      grade = 'A'

    elif avg >= threshold_b:

      grade = 'B'

    elif avg >= threshold_c:

      grade = 'C'

    else:

      grade = 'F'


    classified[name] = (avg, grade)

    
  return classified


# Task 3: Generate the Report


def generate_report(classified, passing_avg=70):

  """

  Prints a formatted report of student grades and passing statuses.

  Returns the total number of students who passed.

  """

  print("===== Student Grade Report =====")

  
  passed_count = 0

  failed_count = 0


  # Iterate through the classified dictionary

  for name, (avg, grade) in classified.items():

    status = "PASS" if avg >= passing_avg else "FAIL"


    if status == "PASS":

      passed_count += 1

    else:

      failed_count += 1

    # f-string with {name:<9} left-aligns the name in a 9-character wide space

    # {avg:.2f} forces 2 decimal places to match the exact example

    print(f"{name:<9} | Avg: {avg:.2f} | Grade: {grade} | Status: {status}")


  total_students = len(classified)

  
  print("================================")

  print(f"Total Students : {total_students}")

  print(f"Passed    : {passed_count}")

  print(f"Failed    : {failed_count}")


  return passed_count



# Main Block: Execution Sequence


if __name__ == "__main__":

  # Sample data carefully chosen to output the exact averages in your example

  student_data = {

    "Alice": [85, 90, 80, 90], # Average: 86.25

    "Bob": [60, 65, 60, 65],  # Average: 62.50

    "Clara": [95, 100, 95, 95] # Average: 96.25

  }


  # Calling the functions in sequence, feeding output into the next

  student_averages = process_scores(student_data)

  student_classifications = classify_grades(student_averages)

  total_passed = generate_report(student_classifications)