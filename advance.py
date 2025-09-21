# #newly added
# #Walrus operator
# from typing import List,Union,Tuple

# n : int = 5

# name : str = "sushit"

# def sum(a: int,b: int) -> int:
#   return a+b




#match case
def http_status(status):
  match status:


    case 200:
      return "ok"
    case 404:
      return "Not found"
    case 500:
      return "Internal server error"
    case 600:
            "unknown status"
print(http_status(600))
 