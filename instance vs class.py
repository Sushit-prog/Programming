class Employee:
  
  language = "py" #class attribute
  salary = 1200000
#self parameter
  def getInfo(self):
    print(f"The language is  {self.language}, The salary is {self.salary}")
  
 
  def greet(self):
    print("Good evening")


#memeory is allocated only after object instantion
# #to create an object
sushit = Employee()
sushit.name = "LordSushit"#object/instance attribute
sushit.language = "Javascript"
sushit.getInfo()
sushit.greet()
# print(sushit.language,sushit.salary)

#instance attribute takes prefrence over class attributes during assignment and retreival


