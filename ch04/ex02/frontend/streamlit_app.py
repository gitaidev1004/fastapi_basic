import streamlit as st
import httpx
import pandas as pd

API_BASE = "http://127.0.0.1:8000/api"

st.set_page_config(page_title="Demo Dashboard", layout="wide")
st.title("Demo Streamlit Template")

with st.sidebar:
    st.header("설정")
    points = st.slider("포인트 수", 10, 500, 100)
    refresh = st.button("갱신")

def fetch_data(points=100):
    resp = httpx.get(f"{API_BASE}/metrics", params={"points": points}, timeout=5.0)
    return pd.DataFrame(resp.json().get("items", []))

if st.button("데이터 불러오기") or refresh:
    df = fetch_data(points)
    st.dataframe(df.head())
else:
    st.info("왼쪽에서 파라미터를 선택하고 '데이터 불러오기'를 누르세요.")
