
import streamlit as st

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍓",
    layout="centered"
)

# 디자인 CSS
st.markdown("""
<style>
.stApp {
    background-color: #FCE4EC;
}

.block-container {
    max-width: 750px;
    padding-top: 2rem;
}

.main-title {
    text-align: center;
    color: #D85C88;
    font-size: 38px;
    font-weight: bold;
}

.sub-title {
    text-align: center;
    color: #A64D70;
    font-size: 18px;
}

.notice {
    background-color: #FFF8F0;
    color: #A64D70;
    padding: 15px;
    border-radius: 15px;
    text-align: center;
    margin-bottom: 20px;
}

.menu-name {
    color: #70465A;
    font-size: 19px;
    font-weight: bold;
    padding: 8px;
}

div.stButton > button {
    background-color: #F8BBD0;
    color: #A33E68;
    border: none;
    border-radius: 20px;
    font-weight: bold;
    width: 100%;
}

div.stButton > button:hover {
    background-color: #EFA0BD;
    color: white;
    border: none;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFF8F0;
    border-radius: 18px;
    border: 1px solid #F5C5D5;
    padding: 8px;
}
</style>
""", unsafe_allow_html=True)

# 제목
st.markdown(
    '<div class="main-title">🍓 두근두근 급식실 🍓</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">12월 3일 (목) 오늘의 점심 메뉴</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="notice">💕 마음에 드는 메뉴에 하트를 눌러주세요! 💕</div>',
    unsafe_allow_html=True
)

# 메뉴
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 하트 수 저장
if "likes" not in st.session_state:
    st.session_state.likes = {
        menu: 0 for menu in menu_list
    }

# 메뉴 출력
for i, menu in enumerate(menu_list):
    with st.container(border=True):
        col1, col2 = st.columns([3, 1])

        with col1:
            st.markdown(
                f'<div class="menu-name">🍽️ {menu}</div>',
                unsafe_allow_html=True
            )

        with col2:
            current_likes = st.session_state.likes[menu]

            if st.button(
                f"❤️ {current_likes}",
                key=f"btn_{menu}"
            ):
                st.session_state.likes[menu] += 1
                st.rerun()

# 인기 메뉴
st.divider()

best_menu = max(
    menu_list,
    key=lambda menu: st.session_state.likes[menu]
)

st.markdown(
    f"""
    <div style="
        background-color:#F8BBD0;
        padding:20px;
        border-radius:20px;
        text-align:center;
        color:#8E3B5D;
    ">
        <h3>🏆 오늘의 인기 메뉴 🏆</h3>
        <h2>🍽️ {best_menu}</h2>
        <h3>❤️ {st.session_state.likes[best_menu]}개</h3>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; color:#AD6683;'>"
    "오늘도 맛있는 점심시간 되세요! 🌷"
    "</p>",
    unsafe_allow_html=True
)
