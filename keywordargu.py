# keyword argument = an argumet preceded by an identifier helps with readability oer of arguments doesn't matter 
# 1. positional 2.default 3.keyword 4.arbitary


# def hello(greeting,title,firstName,lastname):
#   print(f"{greeting} {title}{firstName} {lastname}")


# hello(title="Mr.",firstName="Sushit",lastname="Pakrashy",greeting="hello")

# for x in range(1,11):
#   print(x, end=" ")

def get_phone(country,area,first,last):
  return f"{country}-{area}-{first}-{last}"

phone_num = get_phone(country=91,area=123,first=456,last=789)

print(phone_num)