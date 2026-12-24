students = [
    ("Arun",85),
    ("Priya",92),
    ("Kumar",45),
    ("Divya",76),
    ("Ravi",32)
]
   
def grading (marks):
    if marks>=90:
        return "A"
    elif marks>=75:
        return "B"
    elif marks>=60:
        return "C"
    elif marks>=40:
        return "D"
    else:
        return "F"
    
def search_students(student,name):
    for i in students:
        if i[0].lower() == name.lower():
            grade = grading(i[1])
            print ("Result:",i[0],"-",i[1],"-",grade)
            return
    print("Student not found")
    
total = 0
for i in students:
    total += i[1]
    
average = total / len(students)
print("Average marks:%.2f" % average)
    
top_student = students[0]
for i in students:
    if i[1] > top_student[1]:
        top_student = i
        print("top student:",top_student[0],"-",top_student[1])
        
passed = []
failed = []
for i in students:
    if i[1]>=40:
        passed.append(i[0])
    else:
        failed.append(i[0])
print("Passed students:",",".join(passed))
print("Failed students:",",".join(failed))  

rank_list = sorted(students,key=lambda x: x[1],reverse =True)   

print("\n Rank list:")
for i in rank_list:
     print(i[0],"-",i[1],"-",grading(i[1]))
     
name = input("\nEnter student name:")     
search_students(students,name)
       