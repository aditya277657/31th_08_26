def find_avg_marks(marks):
    sum_of_marks=sum(marks)
    no_of_subject=len(marks)
    avg_marks=sum_of_marks/no_of_subject
    return avg_marks

def calc_grade(avg_marks):
    if avg_marks >=50:
        grade='a'
    elif avg_marks >=60:
        grade='b'
    elif avg_marks >=30:
        grade='c'
    else:
        grade='g'
    return grade
                

marks=[45,55,21,48,36,33]
avg_marks=find_avg_marks(marks)
print("avg marks:",avg_marks)
grade=calc_grade(avg_marks)
print("avg_grade:",grade)
def table(n):
    i=1
    while i<=10:
     print(n*i)
    i=i+1
table(5)

def stud(name,surname):
    print(name,surname)
stud(name='sarpanch',surname='yadav ji')                           
    