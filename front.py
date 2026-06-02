import streamlit as st
import requests

api_url = "http://127.0.0.1:8000/predict"

st.title("NEWS")
st.write("Введите текст новости.")

user_input = st.text_area("Введите текст новости:")

if st.button("Классифицировать"):
    if user_input.strip():
        response = requests.post(api_url, json={"word": user_input})

        if response.status_code == 200:
            data = response.json()
            st.success(f"**Категория: {data['class']}**")
            st.markdown(f"**Переведённый текст:** {data['translated']}")
        else:
            st.error("Ошибка подключения к API.")
    else:
        st.warning("Пожалуйста, введите текст!")