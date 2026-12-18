import streamlit as st
from brain import get_reply

st.title("LibraBot ♎")
st.write("Hi! I'm LibraBot, your coding helper 💛")

name = st.text_input("Your name?")
user = st.text_input("You:")

if st.button("Send"):
    st.write("LibraBot: " + get_reply(user, name))
