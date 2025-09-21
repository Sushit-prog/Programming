# *args = allows you to pass multiple non-key arguments
# **kwargs = allows you to pass multiple keyword arguments
#           *unpacking opertor
# 1.positional 2.default 3.keyword 4. ARBITARY


# def add(*args):
#   total =0
#   for arg in args:
#     total+=arg
#   return total

# print(add(1,2,3,4,5))

# def display_name(*args):
#   for arg in args:
#     print(arg,end=" ")


# display_name("Sushit", "Pakrashy")

# def print_adress(**kwargs):
  
#   for key,value in kwargs.items():
#     print(f"{key}: {value}")

# print_adress(street="123 Fake street",city="detroit",state="MI",zip="700110")

def shipping_label(*args,**kwargs):
  for arg in args:
    print(arg,end=" ")
    print()

    print(f"{kwargs.get('street')}")
    print(f"{kwargs.get('city')} {kwargs.get('state')}",{kwargs.get('zip')})
    


shipping_label("Dr, ","Sushit","pakrashy","III",
               street="123 Fake St,",
               apt="100",
               city="detroit",
               state="MI",
               zip="54321")