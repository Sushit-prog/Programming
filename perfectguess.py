import random

n = random.randint(1,100)
guesses = 0
while( a!=n):
  guesses += 1
  a = int(input("guess a number: "))
  if(a>n):
  print("Lower number please")
