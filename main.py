
import streamlit as st
import random
import pandas as pd

# ==================================
# 1. 기본 설정
# ==================================

st.set_page_config(
    page_title="급식 연구소",
    page_icon="🧪",
    layout="centered"
)

# ==================================
# 2. 디자인 CSS
# ==================================

st.markdown("""
<style>
.stApp {
    background-color: #EAF8F1;
}

.block-container {
    max-width: 800px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 900;
    color: #248B78;
    padding: 10px;
}

.sub-title {
    text-align: center;
    font-size: 17px;
    color: #648C7E;
    margin-bottom: 25px;
}

.notice {
    background-color: #FFF2D9;
    color: #956D31;
    padding: 17px;
    border-radius: 18px;
    text-align: center;
    font-weight: bold;
    margin-bottom: 20px;
}

.menu-card {
    background-color: white;
    border: 2px solid #D3EBDF;
    border-radius: 18px;
    padding: 15px;
    margin-bottom: 10px;
}

div.stButton > button {
    background-color: #48B69D;
    color: white;
    border: none;
    border-radius: 15px;
    font-weight: bold;
    min-height: 45px;
    width: 100%;
}

div.stButton > button:hover {
    background-color: #278C76;
    color: white;
}

div[data-testid="stExpander"] {
    background-color: white;
    border: 1px solid #CDE8DA;
    border-radius: 15px;
}

h1, h2, h3 {
    color: #248B78;
}

</style>
""", unsafe_allow_html=True)

# ==================================
# 3. 제목 및 날짜
# ==================================

st.markdown(
    '<div class="main-title">🧪 급식 연구소 🧪</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    '오늘의 맛있는 메뉴를 탐험해 보세요!'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="notice">'
    '📅 12월 3일 목요일 | 오늘의 점심 연구 시작!'
    '</div>',
    unsafe_allow_html=True
)

# ==================================
# 4. 급식 메뉴 데이터
# ==================================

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
    "친환경잡곡밥": "여러 가지 곡물이 들어간 건강한 밥이에요!",
    "꿀호떡": "달콤한 꿀이 들어간 맛있는 간식이에요!",
    "설렁탕": "소고기를 오랫동안 끓여 만든 따뜻한 국물 요리예요!",
    "고등어무조림": "고등어와 무를 양념에 조린 반찬이에요!",
    "시금치나물": "시금치를 활용한 영양 가득한 반찬이에요!",
    "미트볼데리야끼볶음": "달콤짭짤한 데리야끼 소스의 미트볼이에요!",
    "배추김치": "배추를 발효시켜 만든 대표적인 한국 음식이에요!"
}

# ==================================
# 5. 평가 데이터 초기화
# ==================================

if "ratings" not in st.session_state:
    st.session_state.ratings = {
        menu: 3 for menu in menu_list
    }

if "fortune" not in st.session_state:
    st.session_state.fortune = ""

# ==================================
# 6. 오늘의 급식 운세
# ==================================

st.subheader("🔮 오늘의 급식 운세")

st.write("오늘의 점심에는 어떤 행운이 기다리고 있을까요?")

fortune_list = [
    "🍀 행운 가득! 오늘 점심은 특별할 거예요!",
    "⭐ 맛있는 메뉴를 발견할 수 있는 날이에요!",
    "🌈 새로운 음식에 도전해 보세요!",
    "💚 든든한 점심으로 힘을 얻어 보세요!",
    "🎉 오늘은 즐거운 점심시간이 될 거예요!"
]

if st.button("🎲 오늘의 운세 뽑기"):
    st.session_state.fortune = random.choice(fortune_list)

if st.session_state.fortune:
    st.success(st.session_state.fortune)

st.divider()

# ==================================
# 7. 메뉴 탐험 및 별점 평가
# ==================================

st.subheader("🍽️ 오늘의 메뉴 탐험")

st.caption("메뉴를 눌러 설명을 확인하고 별점을 평가해 보세요!")

for menu in menu_list:

    with st.expander("🍴 " + menu):

        st.write(menu_info[menu])

        rating = st.select_slider(
            "이 메뉴는 얼마나 마음에 드나요?",
            options=[1, 2, 3, 4, 5],
            value=st.session_state.ratings[menu],
            format_func=lambda x: "⭐" * x,
            key="rating_" + menu
        )

        st.session_state.ratings[menu] = rating

        st.caption("현재 평가: " + "⭐" * rating)

st.divider()

# ==================================
# 8. 인기 메뉴 TOP 3
# ==================================

st.subheader("🏆 오늘의 인기 메뉴 TOP 3")

sorted_menu = sorted(
    menu_list,
    key=lambda menu: st.session_state.ratings[menu],
    reverse=True
)

medals = ["🥇", "🥈", "🥉"]

for i in range(3):

    menu = sorted_menu[i]
    rating = st.session_state.ratings[menu]

    with st.container(border=True):

        col1, col2 = st.columns([3, 1])

        with col1:
            st.markdown(
                f"### {medals[i]} {menu}"
            )

        with col2:
            st.markdown(
                f"### {rating}점"
            )

st.divider()

# ==================================
# 9. 선호도 그래프
# ==================================

st.subheader("📊 메뉴 선호도 분석")

chart_data = pd.DataFrame({
    "메뉴": menu_list,
    "별점": [
        st.session_state.ratings[menu]
        for menu in menu_list
    ]
})

st.bar_chart(
    chart_data,
    x="메뉴",
    y="별점",
    y_axis_label="별점",
    height=350
)

# ==================================
# 10. 마무리 화면
# ==================================

st.markdown("""
<div style="
    background-color:#D8F1E5;
    border:2px solid #B6E1CE;
    padding:25px;
    border-radius:22px;
    text-align:center;
    margin-top:25px;
">
    <h2 style="color:#248B78;">
        🧪 오늘의 급식 연구 완료!
    </h2>
    <p style="color:#527C6C;">
        여러분의 평가로 오늘의 인기 메뉴를 선정했어요!
    </p>
    <h3 style="color:#248B78;">
        맛있는 점심시간 되세요! 💚
    </h3>
</div>
""", unsafe_allow_html=True)

