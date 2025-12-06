import streamlit as st

st.title("Streamlit 실행 모델 데모")

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("증가"):
    st.session_state.count += 1

st.write("클릭 횟수:", st.session_state.count)
