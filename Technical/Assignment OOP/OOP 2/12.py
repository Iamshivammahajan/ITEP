
class Exam:
    count = 0

    def __init__(self, name, totalMarks, passingMarks):
        self.name = name
        self.totalMarks = totalMarks
        self.passingMarks = passingMarks
        Exam.count += 1

    def checkResult(self, marks):
        if 0 <= marks <= self.totalMarks:
            if marks >= self.passingMarks:
                return "Pass"
            else:
                return "Fail"
        return "Invalid Marks"

    def calculateGrade(self, marks):
        if marks < 0 or marks > self.totalMarks:
            return "Invalid Marks"

        percentage = (marks / self.totalMarks) * 100

        if percentage >= 90:
            return "A"
        elif percentage >= 75:
            return "B"
        elif percentage >= 50:
            return "C"
        else:
            return "Fail"

    def display(self, marks):
        print("Exam:", self.name)
        print("Total Marks:", self.totalMarks)
        print("Obtained Marks:", marks)
        print("Result:", self.checkResult(marks))
        print("Grade:", self.calculateGrade(marks))
        print("Total Exams:", Exam.count)


e1 = Exam("Python", 100, 35)
e2 = Exam("Java", 100, 35)

e1.display(85)