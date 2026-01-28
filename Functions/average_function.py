# Average Function
# Define a function that:
#
# (1) takes a list as an argument
#
# (2) returns the average value of the list items.
#
# For example, if I called your function with foo([10, 20, 30, 40]) it should return 25 which is the average of the numbers of the list.
#
# Note: You can name the function anyway you want. It's enough to define the function. There is no need to call it.
from ErrorHandling.forloop_test import count


def averageaa(items):
    sum1 = 0
    count1 =0
    for item in items:
        count1 = count1 + 1
        sum1 = sum1 + item
    return float(sum1 / count1)

print(averageaa([10,20,30,40]))