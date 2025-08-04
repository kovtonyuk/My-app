import sys
import os
import streamlit as st
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from main import main

st.title("Credit Analyst Bot - MVP")

if st.button("Run Analysis"):
    st.write("Запускаємо аналіз...")
    main()
    st.success("Готово! Перевір дані у Telegram або PDF файлі")