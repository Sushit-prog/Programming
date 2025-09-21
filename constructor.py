# class Employee:
#   name = "sushit"
#   language = "py"
#   salary = 1200000

#   def __init__(self,name,salary,language):#dunder method which is automatically called
#     self.name = name
#     self.salary = salary
#     self.language = language
#     print("i am creating an object")

#   def getInfo(self):
#     print(f"The language is  {self.language}, The salary is {self.salary}")
  
#   @staticmethod
#   def greet(self):
#     print("Good evening")


# sushit = Employee("Sushit",1300000,"Javascript")
# # sushit.name = "LordSushit"
# sushit.language = "Jvascript"
# sushit.getInfo()
# print(sushit.name,sushit.language,sushit.salary)

# # Suresh = Employee()
# # Suresh.name = "Suresh"  
# # print(Suresh.name,Suresh.salary,Suresh.language)



#probems on oops

# class Programmer:
#   company = "Microsoft"
#   def __init__(self,name,salary,pincode):
#     self.name = name
#     self.salary = salary
#     self.pincode = pincode

# p = Programmer("Sushit",1200000,245001)
# r = Programmer("Rohan",200000,245001)
# print(p.name,p.salary,p.pincode,p.company)
# print(r.name,r.salary,r.pincode,r.company)


#calculator
class Calculator:
  def __init__(self,n):
    self.n = n


  def square(self):
    print(f"The square is {self.n*self.n}")

a = Calculator(4)
a.square
    