import streamlit as st
import requests
import os

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(
    page_title="🎵 플레이리스트 추천",
    page_icon="🎵",
    layout="centered",
)

st.title("🎵 플레이리스트 추천기")
st.markdown("지금 기분, 좋아하는 장르, 하고 있는 활동을 알려주세요!")
st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    mood = st.selectbox(
        "오늘의 기분",
        ["행복", "슬픔", "설렘", "지침", "집중"],
    )

with col2:
    genre = st.selectbox(
        "선호 장르",
        ["발라드", "팝송", "인디 음악", "밴드 음악"],
    )

with col3:
    activity = st.selectbox(
        "현재 활동",
        ["운동", "휴식", "드라이브", "여행"],
    )

st.divider()

if st.button("🎧 플레이리스트 추천받기", use_container_width=True, type="primary"):
    with st.spinner("플레이리스트를 찾는 중..."):
        try:
            response = requests.post(
                f"{BACKEND_URL}/recommend",
                json={"mood": mood, "genre": genre, "activity": activity},
                timeout=10,
            )
            response.raise_for_status()
            data = response.json()

            if not data["tracks"]:
                st.warning("현재 플레이리스트에는 추천할 만한 곡이 없습니다 !")
            else:
                st.success("추천 완료!")
                st.divider()

                st.subheader(data["playlist_name"])
                st.markdown(f"**{data['description']}**")

                st.divider()
                st.markdown("**추천 트랙**")
                for i, track in enumerate(data["tracks"], 1):
                    st.markdown(f"{i}. {track}")

        except requests.exceptions.ConnectionError:
            st.error("서버에 연결할 수 없습니다. 서버가 실행 중인지 확인해주세요.")
        except Exception as e:
            st.error(f"오류가 발생했습니다: {str(e)}")
