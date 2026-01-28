# For Loops and Conditionals 1
# Your task for this exercise is to:
#
# (1) loop over the colors items
#
# (2) print out the item in every loop if the item is greater than 50.
#
# In other words, the output of your program would be:
#
# 98
# 54
# 54

colors = [11, 34, 98, 43, 45, 54, 54]
count = 0
for color in colors:
    if int(color) > 50:
        count = count + 1
        print(f"{count} | {color}")

passwords = ["acasd9983k", "34aiufaac99", "98jjanf", "afjj879"]
for pwd in passwords:
    if len(pwd) < 8:
        print(pwd)

count = 0
filenames = ["report.txt", "downloads.txt", "success.txt", "folders.txt"]
for filename in filenames:
    count = count + 1
    print(f"{count} | {filename.removesuffix(".txt").capitalize()}")