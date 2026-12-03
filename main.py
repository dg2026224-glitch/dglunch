
import streamlit as st
import random
import pandas as pd

st.set_page_config(
    page_title="급식 연구소",
    page_icon="🧪",
    layout="centered"
)

# -------------------------
# 1. 디자인
# -------------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg, #DDF4ED, #F7FFF9);
}

.block-container {
    max-width: 850px;
    padding-top: 2rem;
}

.main-title {
    text-align: center;
    font-size: 40px;
    font-weight: 900;
    color: #247F70;
}

.subtitle {
    text-align: center;
    color: #658B7E;
    font-size: 16px;
}

div.stButton > button {
    background: #45B6A0;
    color: white;
    border: none;
    border-radius: 15px;
    font-weight: bold;
    min-height: 42px;
}

div.stButton > button:hover {
    background: #278E7C;
    color: white;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #D2EDE3;
    border-radius: 18px;
}

h1, h2, h3 {
    color: #247F70;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# 2. 제목
# -------------------------
st.markdown(
    '<div class="main-title">🧪 급식 연구소</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">오늘의 급식, 최고의 메뉴를 찾아라!</div>',
    unsafe_allow_html=True
)

st.write("")

st.info("📅 12월 3일 목요일 | 오늘의 점심 탐험 시작!")

# -------------------------
# 3. 급식 메뉴
# -------------------------
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

menu_info = {
    "친환경잡곡밥": "여러 곡물이 들어간 건강한 밥!",
    "꿀호떡": "달콤한 꿀이 들어간 인기 간식!",
    "설렁탕": "따뜻하고 깊은 맛의 국물 요리!",
    "고등어무조림": "고등어와 무가 어우러진 반찬!",
    "시금치나물": "영양 가득 초록색 채소 반찬!",
    "미트볼데리야끼볶음": "달콤짭짤한 소스의 미트볼!",
    "배추김치": "한국인의 대표적인 발효 음식!"
}

# -------------------------
# 4. 평가 데이터 저장
# -------------------------
if "ratings" not in st.session_state:
    st.session_state.ratings = {
        menu: 0 for menu in menu_list
    }

if "fortune" not in st.session_state:
    st.session_state.fortune = ""

# -------------------------
# 5. 오늘의 급식 운세
# -------------------------
st.subheader("🔮 오늘의 급식 운세")

fortune_list = [
    "🍀 오늘은 가장 좋아하는 메뉴가 나올지도!",
    "⭐ 오늘의 점심은 특별한 행운을 가져다줄 거예요!",
    "🌈 새로운 메뉴에 도전해 보는 건 어떨까요?",
    "💚 맛있는 점심으로 에너지를 충전하세요!",
    "🎉 오늘은 급식 만족도 최고인 날!"
]

if st.button("🎲 나의 급식 운세 확인하기"):
    st.session_state.fortune = random.choice(fortune_list)

if st.session_state.fortune:
    st.success(st.session_state.fortune)

st.divider()

# -------------------------
# 6. 메뉴 탐험 및 별점 평가
# -------------------------
st.subheader("🍽️ 오늘의 메뉴 탐험")
st.caption("메뉴를 열어 설명을 확인하고 별점을 선택해 보세요!")

for menu in menu_list:
    with st.expander(f"🍴 {menu}"):

        st.write(menu_info[menu])

        rating = st.select_slider(
            "이 메뉴는 얼마나 마음에 드나요?",
            options=[1, 2, 3, 4, 5],
            value=st.session_state.ratings[menu],
            format_func=lambda x: "⭐" * x,
            key=f"rating_{menu}"
        )

        st.session_state.ratings[menu] = rating

        st.caption(f"현재 평가: {'⭐' * rating}")

st.divider()

# -------------------------
# 7. 인기 메뉴 순위
# -------------------------
st.subheader("🏆 오늘의 인기 메뉴 TOP 3")

sorted_menu = sorted(
    menu_list,
    key=lambda x: st.session_state.ratings[x],
    reverse=True
)

for rank, menu in enumerate(sorted_menu[:3], start=1):
    rating = st.session_state.ratings[menu]

    if rank == 1:
        medal = "🥇"
    elif rank == 2:
        medal = "🥈"
    else:
        medal = "🥉"

    with st.container(border=True):
        col1, col2 = st.columns([3, 1])

        with col1:
            st.markdown(f"### {medal} {menu}")

        with col2:
            st.markdown(f"### {rating}점")

st.divider()

# -------------------------
# 8. 선호도 그래프
# -------------------------
st.subheader("📊 메뉴 선호도 분석")

chart_data = pd.DataFrame({
    "메뉴": menu_list,
    "별점": [
        st.session_state.ratings[m]
        for m in menu_list
    ]
})

st.bar_chart(
    chart_data.set_index("메뉴"),
    y="별점",
    y_axis_label="별점",
    height=300
)

# -------------------------
# 9. 마무리
# -------------------------
st.markdown("""
<div style="
    background-color:#DDF4ED;
    padding:22px;
    border-radius:20px;
    text-align:center;
    color:#247F70;
">
    <h2>🧪 급식 연구 완료!</h2>
    <p>여러분의 선택으로 오늘의 인기 메뉴가 결정됩니다!</p>
    <h3>맛있는 점심시간 되세요 💚</h3>
</div>
""", unsafe_allow_html=True)
