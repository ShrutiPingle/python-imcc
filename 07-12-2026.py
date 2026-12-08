import numpy as np
marks=np.array([[10,20,30,40,101],[50,60,70,80,102],[11,22,33,44,103],[55,66,77,88,104]])
studs=np.array(['sneha','bheem','chutki','jaggu'])
# print(marks)
# print(marks.ndim)
# print(marks.shape)
# print(marks.size)
# print(marks.dtype)

#array functions
# print(np.zeros((3,3)))
# print(np.ones((2,4)))
# print(np.arange(1,11))
# print(np.linspace(0,100,5)) #slices array in 5 parts

#indexing and slicing
# print(marks[0]) # markse of 1st studet
# print(marks[:,1]) # marks from column 1 , so second subject
# print(marks[1,2]) # 2nd student 3rd subject
# print(marks[0:2,:]) #marks of first two studs

#mathematical operartions on array
# print(marks+5)
# print(marks*2)
# print(marks-10)
# print(marks/2)

#aggreagation fuction
# print(marks.sum())
# print(marks.mean()) #average
# print(marks.min())
# print(marks.max())

#axis function
print("subject wise avg:",marks.mean(axis=0)) #subject wise avg
print("student wise avg:",marks.mean(axis=1)) #student wise avg

#number of failed students
failed=(marks<40).sum(axis=1)
print("number of falied students:",failed)

#highest marks in each subject
print("highest marks in each subject",marks.max(axis=1))

#lowest marks in each subject
print("lowest marks in each subject",marks.min(axis=1))

#find the total marks obtained by each student
totM=marks.sum(axis=1)
# print("Total marks:",totM)

#each students how much total marks:
for i in range(len(studs)):
  print(f"{studs[i]} : {totM[i]}")

#identify students scoring above 75% avg
stud_avg=marks.mean(axis=1)
print(stud_avg)
top_stud=studs[stud_avg>75]
print("students scoring above 75% avg:",top_stud)

#add grace marks withou allowing any marks to exceed 100
