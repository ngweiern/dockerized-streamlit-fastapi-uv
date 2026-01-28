import streamlit as st
import requests

st.title("Streamlit + FastAPI + uv + docker")

if st.button("Ping Backend"):
    res = requests.get("http://backend:8000/ping")
    st.write(res.json())

if st.button("Pong Backend"):
    res = requests.get("http://backend:8000/pong")
    st.write(res.json())

with st.chat_message("assistant"):
    st.write("Hello human")