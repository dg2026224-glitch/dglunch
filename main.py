import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 표시될 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 앱 화면 맨 위 제목과 날짜 안내
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("마음에 드는 메뉴 옆의 하트 버튼을 눌러 응원해 주세요!")
st.divider()  # 가로 구분선

# 3. 급식 메뉴 리스트 정의
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 4. 하트(좋아요) 수를 저장할 공간 만들기 (session_state)
# 스트림릿은 버튼을 누를 때마다 코드가 처음부터 다시 실행되므로,
# 숫자가 초기화되지 않도록 session_state라는 임시 저장소에 보관해야 합니다.
if "likes" not in st.session_state:
    # 처음 실행할 때만 모든 메뉴의 하트 수를 0으로 초기화합니다.
    st.session_state.likes = {menu: 0 for menu in menu_list}

# 5. 메뉴를 한 줄씩 화면에 보여주기
for menu in menu_list:
    # 한 줄을 왼쪽(메뉴 이름, 비율 3)과 오른쪽(하트 버튼, 비율 1)으로 나눕니다.
    col1, col2 = st.columns([3, 1])

    with col1:
        # 메뉴 이름을 글자로 출력합니다. (vertical_alignment로 버튼과 높이를 맞춥니다)
        st.markdown(f"#### 🍽️ {menu}")

    with col2:
        # 현재 메뉴에 쌓인 하트 개수 가져오기
        current_likes = st.session_state.likes[menu]

        # 하트 버튼 만들기 (버튼 글자에 하트 수 표시)
        # key 값은 버튼마다 겹치지 않게 고유한 이름(메뉴 이름)으로 지정해야 합니다.
        if st.button(f"❤️ {current_likes}", key=f"btn_{menu}"):
            # 버튼을 클릭하면 해당 메뉴의 하트 수를 1 증가시킵니다.
            st.session_state.likes[menu] += 1
            # 바뀐 숫자가 버튼에 즉시 반영되도록 화면을 새로고침합니다.
            st.rerun()
