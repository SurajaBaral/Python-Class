# Grade Classifier - A: 90+, B: 80-89, C: 70-79, D: 60-69, F: <60

def Grade_Classifier(scores):
    parts = scores.strip("[]").split(",")

    score_list = []
    for item in parts:
        score_list.append(float(item))

    # Assign grades using conditional statements
    grades = []
    for score in score_list:
        if score >= 90:
            grade = "A"
        elif score >= 80:
            grade = "B"
        elif score >= 70:
            grade = "C"
        elif score >= 60:
            grade = "D"
        else:
            grade = "F"
        grades.append(grade)

    return score_list, grades


scores = input("Enter scores in format [score1,score2,score3,...]: ")

scores, grades = Grade_Classifier(scores)

for i in range(len(scores)):
    print(f"Score: {scores[i]:.1f} | Grade: {grades[i]}")