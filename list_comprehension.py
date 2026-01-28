filenames = ['1.doc', '2.report', '3.presentation']
#list comprehension
new_filenames = [filename.replace('.','-')+'.txt' for filename in filenames]
print(new_filenames)
