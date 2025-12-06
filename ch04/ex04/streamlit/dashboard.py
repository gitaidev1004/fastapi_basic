import streamlit as st
import pandas as pd
import httpx

API_BASE = "http://127.0.0.1:8000/api"

st.set_page_config(page_title='Demo Dashboard', layout='wide')
st.title("Streamlit - FastAPI Data Dashboard")

with st.sidebar:
    st.header("필터")
    points = st.slider("최근 게시글 수", 1, 20, 5)

def fetch_posts(n=5):
    try:
        resp = httpx.get(f"{API_BASE}/posts", timeout=5.0)
        resp.raise_for_status()
        items = resp.json()
        if not items:
            return pd.DataFrame()
        df = pd.DataFrame(items)
        return df.head(n)
    except Exception as e:
        st.error(f"데이터 로드 실패: {e}")
        return pd.DataFrame()

if st.button('데이터 불러오기'):
    df = fetch_posts(points)
    if df.empty:
        st.info('데이터 없음')
    else:
        st.dataframe(df)
        if not df.empty:
            st.line_chart(df.index)
else:
    st.info('왼쪽에서 필터를 선택하고 데이터를 불러오세요.')
