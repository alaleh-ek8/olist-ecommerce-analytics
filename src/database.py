import os
import pandas as pd
from sqlalchemy import create_engine, text
import streamlit as st

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "olist.db")

engine = create_engine(f"sqlite:///{DB_PATH}")

@st.cache_data
def get_data(query: str):
    with engine.connect() as conn:
        read_sql = pd.read_sql_query(sql=text(query), con=conn)
    return read_sql
