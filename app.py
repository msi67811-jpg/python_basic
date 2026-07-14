import streamlit as st

# --- 1. 페이지 제목 및 레이아웃 설정 ---
st.set_page_config(page_title="자동차 16가지 유형 조합기", layout="centered")

st.title("🚗 자동차 사용자 성향 조합기")
st.markdown("화면 상단에서 4가지 축을 선택하시면 실시간으로 최종 종합 유형이 만들어집니다.")
st.divider()

# --- 2. 메인 화면에 선택 항목 배치 (사이드바 대신 가로로 배치) ---
st.subheader("🔍 핵심 축 직접 선택")

col_f, col_s, col_g, col_o = st.columns(4)

with col_f:
    choice_fuel = st.radio("1. 연료", options=['친환경', '내연기관'])

with col_s:
    choice_size = st.radio("2. 크기", options=['대형', '소형'])

with col_g:
    choice_gender = st.radio("3. 성별", options=['남', '여'])

with col_o:
    choice_origin = st.radio("4. 제조국", options=['국산', '수입'])

st.divider()

# --- 3. 선택한 값들을 하나로 합치기 (최종 종합 유형) ---
final_type = f"{choice_fuel} - {choice_size} - {choice_gender} - {choice_origin}"

# --- 4. 16가지 조합별 추천 자동차 데이터 ---
car_database = {
    "친환경 - 대형 - 여 - 국산": {
        "name": "현대 디 올 뉴 싼타페 하이브리드",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcShror_ahec_EQAPCd5mrAAnhbjztK_bP1fcOyuFGYOOQ&s=10"
    },
    "친환경 - 대형 - 여 - 수입": {
        "name": "포르쉐 카이엔 E-하이브리드",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRpK1_HfV5fCWSA7QTG_GP8U4QUgiX40eoj3dqfTcEbtw&s=10"
    },
    "친환경 - 대형 - 남 - 국산": {
        "name": "기아 EV9",
        "img": "https://image.kmib.co.kr/online_image/2023/0330/2023032921340483026_1680093244_0924294309.jpg"
    },
    "친환경 - 대형 - 남 - 수입": {
        "name": "BMW X5 xDrive50e",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTeeEzAu5bxd0BmcimWHfvcyKQME5_03v7RTIMYvnRq4w&s=10"
    },
    "친환경 - 소형 - 여 - 국산": {
        "name": "기아 EV3",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS3nZ3p2PIyAhDf7FnRg6Bn8GKLZ17VMwKIxJ-5A7z1lw&s=10"
    },
    "친환경 - 소형 - 여 - 수입": {
        "name": "볼보 EX30",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR4SSX6kYVd_P1qDtpAMJPUKTYZybyOliGGLJH8CufxFw&s=10"
    },
    "친환경 - 소형 - 남 - 국산": {
        "name": "현대 아반떼 하이브리드",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTNaHY8MEP3OShXa2_-SW-t5q4-K6Y2Hj4tBpB9JbJI8A&s=10"
    },
    "친환경 - 소형 - 남 - 수입": {
        "name": "테슬라 모델 3",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQcr85PUwUfaVl19uhP0t-HeIZLeKlxCv-StjPx7t-IEg&s=10"
    },
    "내연기관 - 대형 - 여 - 국산": {
        "name": "현대 팰리세이드",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcShror_ahec_EQAPCd5mrAAnhbjztK_bP1fcOyuFGYOOQ&s=10"
    },
    "내연기관 - 대형 - 여 - 수입": {
        "name": "볼보 XC90",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR7BcHAM7UyybRtYxwbAbJfQvrnE3OG_kKjCQg8052qtQ&s=10"
    },
    "내연기관 - 대형 - 남 - 국산": {
        "name": "제네시스 GV80",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ3mOQp1gYkh864sNNTdrr1ERmVz7zvUAeCR068Diwdag&s=10"
    },
    "내연기관 - 대형 - 남 - 수입": {
        "name": "BMW X7",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQzs_Y3_CzVnP80Q1epud0T9mPqptq-SqxVGxJ52IeP7g&s=10"
    },
    "내연기관 - 소형 - 여 - 국산": {
        "name": "현대 코나",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS3nZ3p2PIyAhDf7FnRg6Bn8GKLZ17VMwKIxJ-5A7z1lw&s=10"
    },
    "내연기관 - 소형 - 여 - 수입": {
        "name": "미니 쿠퍼",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQuOGI4MfpAyZafAEYJrypJ6gmLVcKoi9pTbkeaw-LhNw&s=10"
    },
    "내연기관 - 소형 - 남 - 국산": {
        "name": "쉐보레 트랙스 크로스오버",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ9FvAhZH1apBWDd5YjOugxX7hQUskWnqnjRio7_Co3ww&s"
    },
    "내연기관 - 소형 - 남 - 수입": {
        "name": "BMW 3시리즈",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR5wyeaMm08UTEUvCBPVQo7WIqZNZECkWG8KqsQplliHA&s=10"
    },
}

# --- 5. 메인 화면에 최종 결과 출력 ---
st.subheader("🎯 최종 종합 유형")
st.success(f"## **{final_type}**")

st.divider()

# --- 6. 매칭된 자동차 이름 및 사진 출력 ---
st.subheader("🚘 추천 자동차 모델")

car_info = car_database.get(final_type)

if car_info:
    st.markdown(f"### ✅ 오늘의 추천: **{car_info['name']}**")
    st.image(car_info['img'], caption=car_info['name'], use_container_width=True)
else:
    st.info("💡 선택하신 조합에 맞는 자동차와 사진을 데이터베이스에 추가해 보세요!")

st.divider()

st.subheader("💬 자동차 매니저 AI에게 물어보기")
st.markdown("추천받은 차에 대해 궁금한 점이나 기타 자동차 고민을 자유롭게 물어보세요!")

# 챗봇 대화 기록을 위한 세션 초기화
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []

# 기존 대화 화면에 띄우기
for msg in st.session_state.chat_messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 유저 입력창
if user_input := st.chat_input("자동차에 대해 궁금한 점을 입력하세요."):
    # 1. 유저 메시지 화면 표시 및 저장
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.chat_messages.append({"role": "user", "content": user_input})

    # 2. AI 답변 생성 및 표시
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        # 현재 선택된 차종 정보를 문맥으로 함께 넣어주면 AI가 훨씬 똑똑하게 대답합니다.
        context_prompt = f"사용자가 현재 선택한 자동차 유형은 '{final_type}' 이고 추천된 차는 '{car_info['name'] if car_info else '없음'}'입니다. 이 정보를 바탕으로 다음 질문에 친절하게 답해주세요: {user_input}"
        
        response = model.generate_content(context_prompt)
        ai_response = response.text
        message_placeholder.markdown(ai_response)
        
    # 3. AI 답변 저장
    st.session_state.chat_messages.append({"role": "assistant", "content": ai_response})
