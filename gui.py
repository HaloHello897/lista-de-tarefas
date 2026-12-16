import functions
import FreeSimpleGUI as sg
#the above means that instead of typing FreeSimpleGui you type sg
import time
import os

if not os.path.exists("todos.txt"):
    with open("todos.txt", "w") as file:
        pass

label = sg.Text("Digite uma tarefa")
clock = sg.Text("", key="relógio")
input_box = sg.InputText(tooltip="Digite Tarefa", key="tarefa")
add_button = sg.Button("Adicionar", size=10)
list_box = sg.Listbox(values=functions.get_todos(), key="tarefas",
                      enable_events=True, size=[50, 16])

edit_button = sg.Button("Editar")
complete_button = sg.Button("Completar")
exit_button =sg.Button("Sair")

sg.theme("BlueMono")

window = sg.Window("Meu App de Tarefas",
                   layout=[[clock],
                           [label],
                           [input_box, add_button],
                           [list_box, edit_button, complete_button],
                           [exit_button]],
                   font= ('Helvetica', 20))

while True:
    event, values = window.read(timeout=200)
    window["relógio"].update(value=time.strftime("%d %b, %Y %H:%M:%S"))

    match event:
        case "Adicionar":
            todos = functions.get_todos()
            new_todo = values["tarefa"] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
            window["tarefas"].update(values=todos)
        case "Editar":
            try:
                todo_to_edit = values["tarefas"][0]
                new_todo = values["tarefa"]

                todos = functions.get_todos()
                index = todos.index(todo_to_edit)
                todos[index] = new_todo
                functions.write_todos(todos)
                window["tarefas"].update(values=todos)

            except IndexError:
                sg.popup("Por favor selecione um item primeiro.", font=("Helvetica", 20))

        case "Completar":
            try:
                todo_to_complete = values["tarefas"][0]
                todos = functions.get_todos()
                todos.remove(todo_to_complete)
                functions.write_todos(todos)
                window["tarefas"].update(values=todos)
                window["tarefa"].update(value="")
            except IndexError:
                sg.popup("Por favor selecione um item primeiro.", font=("Helvetica", 20))
        case "Sair":
            break

        case "tarefas":
            window["tarefa"].update(value=values["tarefas"][0])
        case sg.WIN_CLOSED:
            break

window.close()