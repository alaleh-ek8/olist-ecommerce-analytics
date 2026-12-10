import os
from dotenv import load_dotenv
from sqlalchemy import create_engine , text
import pandas as pd
import streamlit as st
load_dotenv()
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")
db_name = os.getenv("DB_NAME")
database_URL =  f"postgresql+psycopg2://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
engine = create_engine(database_URL)
@st.cache_data
def get_data(query: str) :
    with engine.connect() as conn:
        read_sql = pd.read_sql_query(sql=text(query), con=conn)
    return read_sql
