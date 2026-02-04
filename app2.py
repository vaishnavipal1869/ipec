import streamlit as st
st.title("age is")
age=st.slider("enter your age")
city=st.selectbox("select your city",["delhi","mumbai","chennai","kolkata"])
if st.button("submit"):
    st.write("hello",age,city)
    