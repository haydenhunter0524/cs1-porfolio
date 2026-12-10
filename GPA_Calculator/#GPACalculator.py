#GPACalculator.py

class course:
    
    def __init__(self, name, credit, grade):
        self.name = name
        self.credit = credit
        self.grade = grade
  
        if credit < 0 :
            raise ValueError("Credits must be a positive interger")
            
        if grade != "A" and grade != "B" and grade != "C" and grade != "D" and grade != "F":
            raise ValueError("grade must be A,B,C,D, or F")
       
            
    def __repr__(self):
        return (f"{self.name}, {self.grade}, {self.credit} credits")
    
    def getPoints(self):
        totalpoints = 0
        if self.grade == "A":
            totalpoints = self.credit * 4
        elif self.grade == "B":
              totalpoints = self.credit * 3
        elif self.grade == "C":
              totalpoints = self.credit * 2
        elif self.grade == "D":
              totalpoints = self.credit * 1
        elif self.grade == "F":
              totalpoints = self.credit * 0
              
        return totalpoints
            
 
            
def calculateGPA(courselist):
    points = 0 
    credit = 0
    for course in courselist:
        
        points += course.getPoints()
        credit += course.credit
    
    
    GPA = points/credit
    return GPA
    

points = 0 
credit = 0
numclasses = int(input("How many courses did you take?"))
courselist = []

for i in range(1, numclasses + 1):
    coursei = course(input(f"What is the name of course {i}?"), int(input(f"How many credits is course {i}?")), input("What grade did you get?").upper())
    courselist += [coursei]
    print(coursei)
    
coursegrade = []
for course in courselist:
    coursegrade += [course.grade]

coursegrade.sort()

for i in coursegrade:
    print(i)

    
print(f"{calculateGPA(courselist): .3f}")
    
    
    
    
    
    
