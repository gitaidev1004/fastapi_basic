import streamlit as st
st.set_page_config(page_title="Streamlit 기본 구조", layout="centered")

st.title("Streamlit 앱 기본 구조")
st.header("1. 기본 구조")
st.write("Streamlit은 파이썬 코드 한 파일로 간단하게 UI를 구성합니다.")

with st.sidebar:
    st.subheader("사이드바 메뉴")
    name = st.text_input("이름을 입력하세요")
    st.write("안녕하세요,", name)
