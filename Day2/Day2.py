import streamlit as st

st.title("Mirai Intership Landing Page")
st.write("my first project are started to implement with the help of Mirai intership to learn new and intresting things.")

#TAKE  USER INPUT 

user_message= st.text_input("what is your faviourite color?")
user_message= st.text_input("what your nationality? ")
# documantation to learn this https://docs.streamlit.io/

if st.button("SUBMIT"):
    st.write(user_message)
