# class Employee:
#   company = "ITC"
#   name = "default name"
#   def show(self):
#     print(f"The name is {self.name} and the salary is {self.company}")

# class Coder:
#   language = "Python"
#   def printLanguage(self):
#     print(f"Out of all the languages here is your language: {self.language}")

# # class Programmer:
# #   company = "ITC Infotech"
# #   def show(self):
# #     print(f"The company is {self.company} and the salary is {self.salary}")

# #   def showLanguage(self):
# #     print("The company is {self.company} and he is good at this {self.language} language")


# class Programmer(Employee,Coder):
#   company = "ITC Infotech"
#   def showLanguage(self):
#     print(f"The company is {self.company} and he is good with {self.language} language")
 
# a = Employee()
# b = Programmer()

# b.show()
# b.printLanguage()
# b.showLanguage()


class Employee:
  
  a =1


class Programmer(Employee):
  b = 2

class Manager(Programmer):
  c = 3

o = Employee()
print(o.a)# Prints the a attribute
# print(o.b)# Shows an error as there is no attribute in Employee class


o = Programmer()
print(o.a,o.b)