# List to store results
grade_results = []

def calculate_grade(marks):
    if marks >= 90:
        return ('A', 'Excellent')
    elif marks >= 80:
        return ('B', 'Very good work')
    elif marks >= 70:
        return ('C', 'Good effort')
    elif marks >= 60:
        return ('D', 'Satisfactory, but improvement needed')
    elif marks >= 50:
        return ('E', 'Pass, but needs very much improvement')
    else:
        return ('F', 'Failed')

def student_result(marks):
    grade, comment = calculate_grade(marks)
    grade_results.append({'Marks': marks, 'Grade': grade, 'Comment': comment})

# Call Fn and store result in List
student_result(95)
student_result(74)
student_result(55)
student_result(40)

print(grade_results)
