import functions
import FreeSimpleGUI as sg
#the above means that instead of typing FreeSimpleGui you type sg

label = sg.Text("Digite uma tarefa")
input_box = sg.InputText(tooltip="Digite Tarefa")
add_button = sg.Button("Adicionar")

window = sg.Window("Meu App de Tarefas", layout=[[label], [input_box, add_button]])

window.read()
window.close()