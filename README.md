# 🎵 플레이리스트 무드 추천 앱

기분, 선호 장르, 현재 활동을 선택하면 어울리는 플레이리스트와 추천 트랙을 알려주는 웹 애플리케이션입니다.

## 기능

- 기분 (행복 / 슬픔 / 설렘 / 지침 / 집중), 장르 (발라드 / 팝송 / 인디 음악 / 밴드 음악), 활동 (운동 / 휴식 / 드라이브 / 여행) 조합으로 플레이리스트 추천
- 선택한 조합에 맞는 곡이 없을 경우 안내 메시지 출력
- FastAPI 백엔드에서 규칙 기반으로 추천 결과 생성 (외부 API, DB 미사용)

## 기술 스택

| 구분 | 기술 |
|------|------|
| Frontend | Streamlit |
| Backend | FastAPI |
| 컨테이너 | Docker, Docker Compose |
| 배포 | AWS EC2 (t2.micro) |

## 프로젝트 구조

```
OSS_final/
├── back/
│   ├── main.py              # FastAPI 앱 (추천 로직)
│   ├── songs.json           # 곡 데이터 (기분_장르 기준)
│   ├── playlist_meta.json   # 플레이리스트 이름 및 설명
│   ├── requirements.txt
│   └── Dockerfile
├── front/
│   ├── app.py               # Streamlit UI
│   ├── requirements.txt
│   └── Dockerfile
└── docker-compose.yml
```

## 실행 방법

### 사전 조건
- Docker, Docker Compose 설치 필요

### 실행

```bash
git clone https://github.com/kyungmin-20/OSS_final.git
cd OSS_final
docker compose up -d --build
```

### 접속
- Streamlit 앱: `http://<서버 IP>:8501`
- FastAPI 문서: `http://<서버 IP>:8000/docs`

## 동작 방식

1. 사용자가 기분 / 장르 / 활동 선택 후 버튼 클릭
2. Streamlit → FastAPI `/recommend` 엔드포인트로 POST 요청
3. FastAPI가 `songs.json`에서 해당 기분+장르 풀을 조회하고 활동 태그로 필터링
4. 최대 3곡을 랜덤 샘플링하여 플레이리스트 이름, 설명, 트랙 목록 반환
5. Streamlit이 결과를 화면에 출력
