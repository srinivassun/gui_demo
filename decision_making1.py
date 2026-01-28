# Password Validation
# Write a program that:
#
# (1) asks users to enter a password using an input() function,
#
# (2) returns "Great password there!" if the password has more than 7 characters. For example:
#
#
#
# (3) returns "Your password is weak." if the password has 7 or fewer characters. For example:
#

password = input("Enter the password : ")
if len(password) > 7:
    print("Great password there!")
else:
    print("Your password is weak.")

# Write a program that:
#
# (1) asks users to enter a password,
#
# (2) returns "Great password there" if the password has more than 7 characters,
#
# (3) returns "Password is OK, but not too strong" if the password has exactly 7 characters,
#
# (4) returns "Your password is weak" if the password has 7 or fewer characters.