import streamlit as st

st.title('오늘은 수요일')

st.divider()

st.header('오늘은 Streamlit 배우는 날​🔥🔥🔥')
st.subheader('Streamlit으로 나만의 데모 페이지 만들기~~~!')

site=st.text_input('나만의 데모 페이지 만들기~')
st.write('입력값 출력',site)

if st.button(f"{site} 접속하기"):
    st.success(f'{site}접속 중!!!')