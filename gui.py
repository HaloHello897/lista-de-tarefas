import functions
import FreeSimpleGUI as sg
#the above means that instead of typing FreeSimpleGui you type sg

label = sg.Text("Digite uma tarefa")
input_box = sg.InputText(tooltip="Digite Tarefa", key="tarefa")
add_button = sg.Button("Adicionar")

window = sg.Window("Meu App de Tarefas",
                   layout=[[label], [input_box, add_button]],
                   font= ('Helvetica', 20))

while True:
    event, values = window.read()
    print(event)
    print(values)
    match event:
        case "Adicionar":
            todos = functions.get_todos()
            new_todo = values["tarefa"] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)

        case sg.WIN_CLOSED:
            break

window.close()