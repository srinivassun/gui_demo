# Complete the function given in the coding area. The function should:
#
# (1) calculate the maximum value of the grades list,
#
# (2) return the calculated value.
#
# After completing the function definition you should call the function and print out its output.
#
# The output of your code would be:
#
# 9.7
#
def get_max():
    grades = [9.6, 9.2, 9.7]
    maximum_value = max(grades)
    return maximum_value

print(get_max())

# The get_max function you created in the previous exercise returned 9.7.
#
# In this exercise, you should:
#
# (1) change the function so this time it returns the following string:
#
# "Max: 9.7, Min: 9.2"
#
# where 9.7 is the maximum, and 9.2 is the minimum.

def get_min_max():
    grades = [9.6, 9.2, 9.7]
    max_value = max(grades)
    min_value = min(grades)
    str = f"Max: {max_value}, Min: {min_value}"
    return str

print(get_min_max())