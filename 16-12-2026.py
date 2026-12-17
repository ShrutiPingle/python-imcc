import numpy as np
import matplotlib.pyplot as plt

# students array
students=np.array(["charu","bharat","swara","ashish","rohan"])

# marks
marks=np.array([
  [78,85,94,82],
  [89,35,96,79],
  [63,65,78,98],
  [34,65,77,66],
  [55,44,33,88]
])

subjects=["Python","DSA","ADBMS","NT"]
print(marks)
print(subjects)

#calculate subject wise avg
sub_avg=marks.mean(axis=0)

#calculate student wise avg
std_avg=marks.mean(axis=1)

# print("Subject wise avg:",sub_avg)
# print("Student wise avg:",std_avg)

# plt.plot(
#   subjects,
#   sub_avg,
#   color="pink",
#   marker="^",
#   linestyle="-",
#   linewidth=2,
#   markersize=8
# )
# plt.title("Subject wise avg")
# plt.xlabel("subjects")
# plt.ylabel("Avergae marks")

# plt.ylim(0,100)
# plt.grid(True)
# plt.show()

# 2 bar chart- Student wise avg
# plt.bar(
#   students,
#   std_avg,
#   color=['pink','yellow']
# )
# plt.title("Student wise avg")
# plt.xlabel("students")
# plt.ylabel("Avergae marks")
# plt.ylim(0,100)
# plt.grid(axis="y")
# plt.show()

# multiple line plots
plt.plot(subjects,marks[0],marker="o",label="charu")
plt.plot(subjects,marks[1],marker="s",label="bharat")
plt.plot(subjects,marks[2],marker="^",label="swara")
plt.plot(subjects,marks[3],marker="d",label="ashish")
plt.plot(subjects,marks[4],marker="*",label="rohan")

plt.title("subject wise stude performance")
plt.xlabel("subjects")
plt.ylabel("marks")
plt.legend()
plt.ylim(0,100)
plt.grid(axis="y")
plt.show()