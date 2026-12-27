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

