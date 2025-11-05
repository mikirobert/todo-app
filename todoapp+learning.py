user_prompt = "Enter a todo:"

todo1 = input(user_prompt)
todo2 = input(user_prompt)
todo3 = input(user_prompt)

todos = [todo1,todo2,todo3,"Hello"]
i = len(todos)
print(todos)
print(f"Aici ai {i} lucruri pe lista")
print(type(todo1))

while i<10:
    user_action =  input("Type add,show,edit, or exit.:")
    user_action = user_action.strip()
    match user_action:
        case 'add':
            todo = input(user_prompt)
            print(f"Ai adaugat in lista: {todo.capitalize()}")
            todos.append(todo)
            i += 1
        case 'show':
            for index, item in enumerate(todos):
                row = f"{index+1}-{item}"
                print(row)
        case 'edit':
            number = int(input("Number of the todo to edit:"))
            number = number -1
            new_todo = input("Enter new todo:")
            todos[number]= new_todo
        case 'exit':
            break

new_todos = [item.strip('\n') for item in todos]
print(f"Lista ta este {new_todos} si va fi salvata in 'todos.txt'")

file = open('todos.txt', 'w')
file.writelines(new_todos)
file.close()