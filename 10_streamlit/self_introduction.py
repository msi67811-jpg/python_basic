import streamlit as st

st.title('🤩나를 소개합니다🤩')

st.divider()
st.subheader('프로필(❁´◡`❁)')
st.write('전진영')
st.write('관심사: 스트레스 해소법 찾기,SSG13연패(최정최고), 지금은 불꽃야구')

st.divider()

st.markdown('오늘의기분: 앞을로 잘 따라갈 수 있을까..?')

col1, col2 = st.columns(2)

with col1:
    st.info('반복되는 미스터리')
    st.write('왜 안될까?')
    st. write('이게 되네..')

    feeling = st.selectbox(
    '지금 내 기분은 어떤가요', 
    options=['😘', '🦹', '😒', '😶‍🌫️'], 
    index=None,
        placeholder="기분을 골라주세요"
    )

    
with col2:
    st.warning('에러 났을 때 내 상태')
    st.write('왜 에러나지?')
    st.write('껐다 키니 되네')








