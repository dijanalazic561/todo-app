while True:
    user_action=input("Type add/show/delete/edit/exit").strip().lower()
    user_action=user_action.strip()
    if "add" in user_action:

        todo=user_action[4:] + "\n"

        with open("todos.txt","r", encoding="utf-8") as file:
            todos=file.readlines()
        todos.append(todo)
        with open("todos.txt","w",encoding="utf-8") as file:
         file.writelines(todos)

    if "show"in user_action:
        with open("todos.txt","r",encoding="utf-8") as file:
            todos=file.readlines()
        for index,item in enumerate(todos):
            item=item.strip("\n")
            row=f"{index+1}-{item}"
            print(row)
    if "edit" in user_action:
        nr=int(input("Enter a nr to edit: "))
        nr-=1

        with open("todos.txt", "r", encoding="utf-8") as file:
            todos = file.readlines()
            print("here is existing todos", todos)
        new_todo=input("Enter a new todo")
        todos[nr]=new_todo +"\n"

        with open("todos.txt", "w", encoding="utf-8") as file:
            file.writelines(todos)

    if "delete" in user_action:
        nr=int(input("Enter nr of todo to delete"))
        with open("todos.txt","r",encoding="utf-8") as file:
            todos=file.readlines()
        index=nr-1
        todo_to_remove=todos[index].strip("\n")
        todos.pop(index)
        with open("todos.txt","w",encoding="utf-8") as file:
           file.writelines(todos)
        removed=todos.pop(index)
        message=f"Deleted:{todo_to_remove}"
        print(message)

    if "exit" in user_action:
        print("Goodbye!")
        break
    if "_" in user_action:
        print("Unknown command")
print("Bye")