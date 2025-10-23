# question 
names= ["justice", "yusuf","morgak","Baba jj","Ahmed"]
grade =["A","B","C","A","C"]

grades = {
    names[0]:grade[0],
    names[1]:grade[1],
    names[2]:grade[2],
    names[3]:grade[3],
    names[4]:grade[4]
    
}
print(grades,id(grades))
print(grades,type(grades))
#print(grades.pop(names[0]))
print(grades.update({"Taiwo":"B"}))
print(grades.update({"ritjimwa":"B"}))
#print(grades.popitem())
print(grades)
grading=tuple(grades)
print(grades,len(grades))
print(grading)