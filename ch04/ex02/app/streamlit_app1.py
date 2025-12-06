import streamlit as st
import requests

st.title("FastAPI 연동 예시")
user_input = st.text_input("검색할 사용자 ID를 입력하세요:")

if st.button("데이터 요청"):
    with st.spinner("서버에서 데이터를 불러오는 중..."):
        response = requests.get(f"http://127.0.0.1:8000/users/{user_input}")
        if response.status_code == 200:
            data = response.json()
            st.success("데이터 수신 완료!")
            st.json(data)
        else:
            st.error("데이터 요청 실패!")
