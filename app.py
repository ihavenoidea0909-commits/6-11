import streamlit as st
import random

st.set_page_config(
    page_title="숫자 맞추기 게임",
    page_icon="🎮"
)

st.title("🎮 숫자 맞추기 게임")

# 게임 초기화
if "answer" not in st.session_state:
    st.session_state.answer = random.randint(1, 100)
    st.session_state.count = 0

st.write("1부터 100 사이의 숫자를 맞춰보세요!")

guess = st.number_input(
    "숫자를 입력하세요",
    min_value=1,
    max_value=100,
    step=1
)

if st.button("확인"):
    st.session_state.count += 1

    if guess < st.session_state.answer:
        st.warning("⬆️ 더 큰 숫자입니다.")
    elif guess > st.session_state.answer:
        st.warning("⬇️ 더 작은 숫자입니다.")
    else:
        st.success(
            f"🎉 정답입니다! {st.session_state.count}번 만에 맞췄습니다."
        )

if st.button("새 게임"):
    st.session_state.answer = random.randint(1, 100)
    st.session_state.count = 0
    st.rerun()

st.write(f"시도 횟수: {st.session_state.count}")
