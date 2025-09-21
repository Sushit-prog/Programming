# usin reusable code

#class = blueprint to create objects 
#when class is defined only a template is defined
class Employee:
  
  language = "py" #class attribute
  salary = 1200000

#memeory is allocated only after object instantion
# #to create an object
sushit = Employee()
sushit.name = "LordSushit"#object/instance attribute
print(sushit.name,sushit.language,sushit.salary)

Suresh = Employee()
Suresh.name = "Suresh"  #here name is object/instance attribute and salary and lang are class attribures as they directly belong to the class
print(Suresh.name,Suresh.salary,Suresh.language)

#an attribute belongs to the class rather than a particular object


