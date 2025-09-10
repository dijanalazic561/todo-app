import functions
import FreeSimpleGUI as sg

label=sg.Text("Type in a to_do")
input_box=sg.InputText(tooltip="Enter todo")
add_button=sg.Button("Add ")
window=sg.Window("My to-do App",layout=[[label],[input_box,add_button]])
window.read()
print("Goodbye")
window.close

