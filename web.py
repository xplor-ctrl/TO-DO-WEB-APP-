import streamlit as st
import funct

todos = funct.get_todos()

def add_todo():
    todo = st.session_state["new_todos"] + "\n"
    todos.append(todo)
    funct.write_todos(todos)

st.title("This is my todo app")
st.subheader("this is a subheader")
st.write("this app is to increase the productivity")

for index,todo in enumerate(todos):
    checkbox=st.checkbox(todo,key=todo)
    if checkbox:
        todos.pop(index)
        funct.write_todos(todos)
        del st.session_state[todo]
        st.rerun()



st.text_input(label='', placeholder='enter the todo...', on_change=add_todo, key='new_todos')

print("hello")

st.session_state