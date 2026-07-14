import streamlit as st

st.title('사용자 입력 받는 페이지')

col1, col2 = st.columns(2)

with col1:
    nickname = st.text_input('레이블:닉네임 입력')
    age = st.number_input('레이블:나이 입력', min_value=13, max_value=100)
    culture = st.selectbox(
        '국적 선택',
        options=['한국', '중국', '일본', '미국', '외계']
        )
    hobby = st.radio(
        '취미선택', 
        options = ['맛집탐방', '영화 감상', '음악 감상', '뜨개질']
        )
    
    agreement = st.checkbox("개인정보 제공 동의")


# (참고) 오른쪽 두 번째 컬럼(col2)은 현재 비어 있는 상태입니다.
with col2:
    if st.button('입력완료'):
        st.write(f'이름이 뭐야?{nickname}')
        st.write(f'몇 살이야?{age}') 
        st.write(f'어디서 왔어?{culture}')
        st.write(f'취미가 뭐야?{hobby}')   
        st.write(f'개인정보 제공에 동의해?{agreement}')
        



