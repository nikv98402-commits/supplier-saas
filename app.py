import streamlit as st
import pandas as pd

from db import init_db
from auth import login, register
from services.scenarios import save_scenario, load_scenarios

from src.data_loader import load_data
from src.model_core import choose_best_supplier

# init DB
init_db()

st.set_page_config(layout="wide")
st.title("🚀 Supplier SaaS Platform")

# =========================================
# 🔐 AUTH
# =========================================
menu = st.sidebar.selectbox("Меню", ["Вход", "Регистрация"])

if menu == "Вход":
    login()
else:
    register()

# =========================================
# 👤 ПРОВЕРКА
# =========================================
if "user" not in st.session_state:
    st.warning("Войди в систему")
    st.stop()

st.success(f"Ты вошёл как: {st.session_state['user']}")

# =========================================
# 📂 ЗАГРУЗКА
# =========================================
file = st.file_uploader("Загрузи Excel", type=["xlsx"])

if file:

    df = load_data(file)
    result = choose_best_supplier(df)

    st.subheader("📊 Результаты")
    st.dataframe(result.head())

    # =========================================
    # 💾 СОХРАНЕНИЕ
    # =========================================
    scenario_name = st.text_input("Название сценария")

    if st.button("Сохранить сценарий"):
        save_scenario(
            st.session_state["user"],
            scenario_name,
            result.to_dict()
        )
        st.success("Сценарий сохранён")

    # =========================================
    # 📂 ЗАГРУЗКА СЦЕНАРИЕВ
    # =========================================
    st.subheader("📂 Мои сценарии")

    scenarios = load_scenarios(st.session_state["user"])

    for name, data in scenarios:
        if st.button(f"Загрузить: {name}"):
            st.write(pd.DataFrame(data))