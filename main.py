print("Hello World")
user_input = input("Please enter your name: ")
print('Hello',user_input)

user_prompt = "Please enter to do : "
todos = []
count = 0
while count < 2:
    todo = input(user_prompt)
    todos.append(todo)
    count += 1
    print(todo.capitalize())
    print(todos)




