from functools import reduce
# class bkacc:
#   def __init__(self,bkno,holname,bal):
#     self.bkno=bkno
#     self.holname=holname
#     self.bal=bal

#   def disp(self):
#     print(f"details:\n acc no.:{self.bkno} | holder name: {self.holname} | balance: {self.bal}")

# b1=bkacc(101,"shruti",7000)
# b1.disp()

#------------------------------------------------------------
# class bkacc:
#   def __init__(self):
#     self.__bal=0

#   def setbal(self,amt):
#     if amt>=0:
#       self.__bal=amt
#     else: 
#       print("invalid amount")
  
#   def getbal(self):
#     return self.__bal

# b1=bkacc()
# b1.setbal(7000)
# print(b1.getbal())

#----------------------------------------------------
# class bkacc:
#   def __init__(self):
#     print("object constructed")

#   def __del__(self):
#     print("object destructed")

# b1=bkacc()
# del b1

#-------------------------------------------------------
# class emp:
#   def __init__(self,nm):
#     self.nm=nm

#   def disp(self):
#     print("emp name: ",self.nm)

# class mang(emp):
#   def show(self):
#     print("Manager class",self.nm)

# m1=mang("shruti")
# m1.disp()
# m1.show()

#----------------------------------------------------
# class emp:
#   def __init__(self,nm):
#     self.nm=nm

# class mang(emp):
#   def __init__(self,nm,sal):
#     super().__init__(nm)
#     self.sal=sal

#   def disp(self):
#     print(self.nm,"|",self.sal)

# m1=mang("shruti",30000)
# m1.disp()

#-----------------------------------------------------
# class nums:
#   def __init__(self,val):
#     self.val=val

#   def __add__(self,obj):
#     return nums(self.val+obj.val)

# n1=nums(10)
# n2=nums(20)
# n3=n1+n2
# print(n3.val)

#------------------------------------------------------
# class clac:
#   str1="hello world"

#   @classmethod
#   def disp(cls):
#     print(cls.str1)

#   @staticmethod
#   def add(a,b):
#     return a+b

# # print(clac.add(10,24))
# clac.disp()

#---------------------------------------------------------
# def ann_sal(month_sal):
#   return month_sal*12
# print(ann_sal(40000))

# def sal_cal(sal):
#   def bonus():
#     return sal*0.10
#   return sal+bonus()
# print(sal_cal(40000))

# sq=lambda x: x*x
# print(sq(4))

# sal=[10000,26000,30000]
# res=list(map(lambda x:x*2,sal))
# res= list(filter(lambda x: x>25000,sal))
# res= reduce(lambda x,y:x+y ,sal)
# print(res)

#---------------------------------------------------
# def decorator(func):
#   def wrapper():
#     print("Function started")
#     func()
#     print("Function ended")
#   return wrapper

# @decorator
# def disp():
#   print("hello me")

# disp()
#----------------------------------
# def nums():
#   for i in range(1,6):
#     yield i

# for num in nums():
#   print(num)

#------------------
# import random
# import math
# from datetime import datetime

# import importlib

# importlib.reload(random)

# now=datetime.now()
# print(now)
# print(now.date())
# print(now.time())

# num=random.randint(1,100)
# print(num)

#-----------------------------------------------------
# import asyncio

# async def task1():
#   print("t1 started")
#   await asyncio.sleep(1)
#   print("t1 complete")

# async def task2():
#   print("t2 started")
#   await asyncio.sleep(1)
#   print("t2 complete")

# async def main():
#   await asyncio.gather(task1(),task2())

# asyncio.run(main())

#---------------
# from threading import Thread
# def task1():
#   for i in range(1,3):
#     print("\nt1: ",i)

# def task2():
#   for i in range(1,3):
#     print("\nt2: ",i)  

# t1=Thread(target=task1)
# t2=Thread(target=task2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("Both tasks completed")

#-----------
# from threading import Thread
# import threading
# import time

# cnt=0
# lck=threading.Lock()

# def incre():
#   global cnt
#   for i in range(1000):
#     with lck:
#       cnt+=1

# t1=Thread(target=incre)
# t2=Thread(target=incre)

# t1.start()
# t2.start()
# t1.join()
# t2.join()

# print("Final cnt: ",cnt)