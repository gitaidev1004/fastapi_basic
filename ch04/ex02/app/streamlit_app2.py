import streamlit as st
import requests
import pandas as pd

response = requests.get("http://127.0.0.1:8000/items")
if response.ok:
    data = response.json()
    df = pd.DataFrame(data)
    st.dataframe(df)
    st.write(f"총 {len(df)}개의 항목이 로드되었습니다.")
