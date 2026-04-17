import streamlit as st
from db import get_connection


def login():
    st.sidebar.title("🔐 Вход")

    username = st.sidebar.text_input("Логин")
    password = st.sidebar.text_input("Пароль", type="password")

    if st.sidebar.button("Войти"):

        conn = get_connection()
        c = conn.cursor()

        c.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = c.fetchone()

        if user:
            st.session_state["user"] = username
            st.success("Вход выполнен")
        else:
            st.error("Неверные данные")


def register():
    st.sidebar.title("📝 Регистрация")

    username = st.sidebar.text_input("Новый логин")
    password = st.sidebar.text_input("Новый пароль", type="password")

    if st.sidebar.button("Создать аккаунт"):

        conn = get_connection()
        c = conn.cursor()

        try:
            c.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password)
            )
            conn.commit()
            st.success("Аккаунт создан")
        except:
            st.error("Пользователь уже есть")