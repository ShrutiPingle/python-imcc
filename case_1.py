# sname="shruti"
# age=21
# per1=92.0
# admitted=True
# print(type(sname))
# print(type(age))
# print(type(per1))
# print(type(admitted))

# m1=int(input("enter marks for python: "))
# m2=int(input("enter marks for ADMBS: "))
# m3=int(input("enter marks for NTIM: "))
# tot=m1+m2+m3
# mavg=tot/3
# per= (tot/300)*100

# print("total:",tot)
# print("average:",mavg)
# print("percentage:",per)

# if per>=90:
#   print("Grade: A")
# elif per<=89 and per>=75:
#   print("Grade: B")
# elif per<=74 and per>=60:
#   print("Grade: C")
# else:
#   print("Grade: D")

# mlist=[75,90,88,67,57]
# print(max(mlist))
# print(min(mlist))
# print(sum(mlist))

# sd={"name":"shruti","age":21,"course":"MCA"}
# for key,val in sd.items():
#   print(key,":",val)

# subs=("python","dsa","ntim","adbms","pracs")
# print(subs[0]," ",subs[-1])

# squ=[i*i for i in range (1,11)]
# print(squ)

# even=[i for i in range(1,21) if i%2==0]
# print(even)

# for i in range (1,11):
#   if i==3:
#     continue
#   if i==8:
#     break
#   if i==5:
#     pass
#   print(i)

# i=1
# while(i<=5):
#   print(i)
#   i+=1
# else:
#   print("loop completed")

# with open("studs1.txt","w") as fs:
#   fs.write("shruti\n")
#   fs.write("bheem\n")
#   fs.write("chutki\n")

# f1=open("studs.txt","r")
# all=f1.read()
# print(all)
# f1.close()

# f2=open("studs.txt","r")
# all=f2.readlines()
# print(all)
# f2.close()

# with open("studs1.txt","w") as fs:
#   names=["shinchan\n","masao\n","kazma\n","nene\n"]
#   fs.writelines(names)

# f = open("studs.txt", "r")
# print(f.read())
# f.seek(0)
# print(f.read())
# f.close()

with open("studs1.txt","a") as fs:
  fs.write("Bo-chan\n")