# f = open("C:\\path\\to\\your\\poem.txt")
# content = f.read()
# if("twinkle" in content):
#   print("The tinkle is present in the content")
# else:
#     print("The tinkle is not present in the content")

 
# f.close()
# import os
# print("Current working directory:", os.getcwd())


# try:
#     f = open("poem.txt")
# except FileNotFoundError:
#     print("poem.txt not found. Creating a new file.")
#     f = open("poem.txt", "w")  # Create the file if it doesn't exist
#     f.write("This is a sample poem.\nTwinkle twinkle little star.")
#     f.close()
#     f = open("poem.txt")  # Reopen the file for reading