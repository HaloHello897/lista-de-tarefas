import time
from functions import get_todos, write_todos
#OR
#import functions
#using functions.get_todos()


now = time.strftime("%d %b, %Y %H:%M:%S")
print("É dia", now)

user_prompt = "Digite adicionar, mostrar, editar, completar ou sair:\n"

# gets user input and strips space characters from it
while True:
    user_action = input(user_prompt)
    user_action = user_action.strip()


    if user_action.startswith("adicionar"):
        todo = user_action[10:]

        # file = open('todos.txt', 'r')
        # todos = file.readlines()
        # file.close()

        # OR

        todos = get_todos()

        todos.append(todo + '\n')

        # writes todos in the file
        write_todos(todos)

    elif user_action.startswith("mostrar"):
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

    elif user_action.startswith("editar"):
        try:
                number = int(user_action[7:])
                # or
                #number = int(input("Number of the todo to edit: \n"))
                number = number - 1

                todos = get_todos()
                new_todo = input("Escreva a nova tarefa: \n")
                todos[number] = new_todo + '\n'

                write_todos(todos)
        except ValueError:
            print("seu comando não é válido")
            continue

    elif user_action.startswith("completar"):
        try:

            #number = int(input("Number of the todo to complete: \n"))
            # or
            number = int(user_action[10:])
            todos = get_todos()

            index = number - 1
            todo_to_remove = todos[index].strip('\n')
            todos.pop(index)

            write_todos(todos)

            message = f"Tarefa {todo_to_remove} foi removida da lista"
            print(message)

        except IndexError:
            print("não há um item com esse número, tente novamente")
            continue

    elif user_action.startswith("sair"):
        break

    else:
        print("You entered an invalid command")

print("Tchau!")