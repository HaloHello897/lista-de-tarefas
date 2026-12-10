import time
from functions import get_todos, write_todos
#OR
#import functions
#using functions.get_todos()


now = time.strftime("%d %b, %Y %H:%M:%S")
print("É dia", now)

user_prompt = "Type add,show, edit, complete or exit:\n"

# gets user input and strips space characters from it
while True:
    user_action = input(user_prompt)
    user_action = user_action.strip()


    if user_action.startswith("add"):
        todo = user_action[4:]

        # file = open('todos.txt', 'r')
        # todos = file.readlines()
        # file.close()

        # OR

        todos = get_todos()

        todos.append(todo + '\n')

        # writes todos in the file
        write_todos(todos)

    elif user_action.startswith("show"):
        todos = get_todos()


        # new_todos = []
        # for item in todos:
        #     new_item = item.strip('\n')
        #     new_todos.append(new_item)
        #OR

        # new_todos = [item.strip("\n") for item in todos]
        #OR

        for index, item in enumerate(todos):
            #Or you could use the next line of code
            item = item.strip('\n')
            item = item.title()
            print(f"{index + 1}: {item}")

    elif user_action.startswith("edit"):
        try:
                # number = int(user_action[5:])
                # or
                number = int(input("Number of the todo to edit: \n"))
                number = number - 1

                todos = get_todos()
                new_todo = input("Enter new todo: \n")
                todos[number] = new_todo + '\n'

                write_todos(todos)
        except ValueError:
            print("your command is not valid")
            continue

    elif user_action.startswith("complete"):
        try:

            number = int(input("Number of the todo to complete: \n"))
            # or
            # number = int(user_action[9:])
            todos = get_todos()

            index = number - 1
            todo_to_remove = todos[index].strip('\n')
            todos.pop(index)

            write_todos(todos)

            message = f"Todo {todo_to_remove} was removed from the list"
            print(message)

        except IndexError:
            print("There is no item with that number")


    elif user_action.startswith("exit"):
        break

    else:
        print("You entered an invalid command")

print("Bye!")