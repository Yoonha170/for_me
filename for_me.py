import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import wave
import io
import base64
import random
import time
from datetime import datetime, timezone, timedelta

plt.rcParams['font.family'] = ['Malgun Gothic', 'NanumGothic', 'sans-serif']
plt.rcParams['axes.unicode_minus'] = False

st.set_page_config(
    page_title="나에게_For Me",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.markdown("""
<style>
@import url('https://googleapis.com');
html, body, [class*="css"] {
    font-family: 'Gowun Batang', serif !important;
}
.stApp {
    background: linear-gradient(135deg, #FFFDF7 0%, #FFF5F8 50%, #F5F0FF 100%);
}
section[data-testid="stSidebar"] {
    background-color: #FFF9F2;
    border-right: 1px solid #F3E5AB;
}
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: rgba(255, 255, 255, 0.85);
    border-radius: 18px !important;
    border: 1.5px solid #F8BBD0 !important;
    box-shadow: 0 4px 15px rgba(244, 143, 177, 0.12);
}
button[kind="primary"] {
    background-color: #F48FB1 !important;
    border-color: #F48FB1 !important;
    border-radius: 12px !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

def generate_tone_wav(sound_type="click"):
    sample_rate = 22050
    buf = io.BytesIO()
    if sound_type == "open":
        t_noise = np.linspace(0, 0.25, int(sample_rate * 0.25), False)
        noise = np.random.normal(0, 0.08, len(t_noise)) * np.sin(np.pi * t_noise / 0.25)
        t_chime = np.linspace(0, 0.6, int(sample_rate * 0.6), False)
        chime = (0.15 * np.sin(2 * np.pi * 523.25 * t_chime) +
                 0.12 * np.sin(2 * np.pi * 659.25 * t_chime) +
                 0.10 * np.sin(2 * np.pi * 783.99 * t_chime)) * np.exp(-3.5 * t_chime)
        audio = np.concatenate([noise, chime])
    elif sound_type == "close":
        t_thud = np.linspace(0, 0.2, int(sample_rate * 0.2), False)
        thud = 0.25 * np.sin(2 * np.pi * 90 * t_thud) * np.exp(-15 * t_thud)
        t_end = np.linspace(0, 0.8, int(sample_rate * 0.8), False)
        end_chime = (0.12 * np.sin(2 * np.pi * 392.00 * t_end) +
                     0.10 * np.sin(2 * np.pi * 329.63 * t_end) +
                     0.12 * np.sin(2 * np.pi * 261.63 * t_end)) * np.exp(-2.8 * t_end)
        audio = np.concatenate([thud, end_chime])
    else:
        t = np.linspace(0, 0.15, int(sample_rate * 0.15), False)
        audio = 0.2 * np.sin(2 * np.pi * 880 * t) * np.exp(-25 * t)

    audio_int16 = np.int16(np.clip(audio, -1.0, 1.0) * 32767)
    with wave.open(buf, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(audio_int16.tobytes())
    return buf.getvalue()

def play_sound(sound_type="click"):
    wav_bytes = generate_tone_wav(sound_type)
    b64 = base64.b64encode(wav_bytes).decode()
    tag = "<audio autoplay><source src='data:audio/wav;base64," + b64 + "' type='audio/wav'></audio>"
    st.markdown(tag, unsafe_allow_html=True)

import os
AUDIO_MAP = {
    "햇볕이 드는 아침": "morning.mp3",
    "바람이 머무는 오후": "second_wind.mp3",
    "별빛이 젖어드는 밤": "jazz.mp3",
    "은하수를 건너는 왈츠": "waltz.mp3",
    "복숭아꽃 흩날리는 무릉도원": "beautiful_nature.mp3",
    "빗소리": "rain.mp3",
    "창밖의 빗소리": "rain.mp3",
    "풀벌레 소리": "cricket_single.mp3",
    "바람 소리": "wind.mp3",
    "반딧불 소리": "cricket_sounds.mp3",
    "장작불 소리": "fireplace.mp3",
    "따뜻한 피아노": "piano.mp3",
    "잔잔한 플루트": "flute.mp3",
    "부드러운 클래식 기타": "guitar.mp3",
    "포근한 첼로": "cello.mp3",
    "차분한 하프": "harp.mp3",
    "조용한 도서관": "library.mp3",
    "숲속 바람 소리": "forest.mp3",
    "사각사각 연필 쓰는 소리": "pencil.mp3"
}
def get_audio_source(track_name):
    fn = AUDIO_MAP.get(track_name, "")
    if fn and os.path.exists(fn):
        return fn
    return generate_ambient_preview(track_name)
import os
AUDIO_MAP = {
    "햇볕이 드는 아침": "morning.mp3",
    "바람이 머무는 오후": "second_wind.mp3",
    "별빛이 젖어드는 밤": "jazz.mp3",
    "은하수를 건너는 왈츠": "waltz.mp3",
    "복숭아꽃 흩날리는 무릉도원": "beautiful_nature.mp3",
    "빗소리": "rain.mp3",
    "창밖의 빗소리": "rain.mp3",
    "풀벌레 소리": "cricket_single.mp3",
    "바람 소리": "wind.mp3",
    "반딧불 소리": "cricket_sounds.mp3",
    "장작불 소리": "fireplace.mp3",
    "따뜻한 피아노": "piano.mp3",
    "잔잔한 플루트": "flute.mp3",
    "부드러운 클래식 기타": "guitar.mp3",
    "포근한 첼로": "cello.mp3",
    "차분한 하프": "harp.mp3",
    "조용한 도서관": "library.mp3",
    "숲속 바람 소리": "forest.mp3",
    "사각사각 연필 쓰는 소리": "pencil.mp3"
}
def get_audio_source(track_name):
    fn = AUDIO_MAP.get(track_name, "")
    if fn and os.path.exists(fn):
        return fn
    return generate_ambient_preview(track_name)
def generate_ambient_preview(track_name):
    sample_rate = 16000
    t = np.linspace(0, 3.0, int(sample_rate * 3.0), False)
    seed = sum(ord(c) for c in track_name)
    base_freq = 220 + (seed % 120)
    if "소리" in track_name:
        sig = np.random.normal(0, 0.04, len(t)) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.5 * t))
    else:
        sig = (0.08 * np.sin(2 * np.pi * base_freq * t) +
               0.05 * np.sin(2 * np.pi * (base_freq * 1.25) * t) +
               0.04 * np.sin(2 * np.pi * (base_freq * 1.5) * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.3 * t))
    buf = io.BytesIO()
    audio_int16 = np.int16(np.clip(sig, -1.0, 1.0) * 32767)
    with wave.open(buf, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(audio_int16.tobytes())
    return buf.getvalue()

default_states = {
    "saved_theme": "자동/일반",
    "saved_weather": "☀️ 맑음",
    "saved_bgm": "가사 없는 음악",
    "saved_bg_place": "포근한 구름방",
    "saved_season": "🌸 봄 의상",
    "saved_outfit": "봄-포근한 파스텔 니트와 면바지",
    "saved_acc": ["기본 날개", "기본 천사링"],
    "saved_mood": "평온함",
    "saved_emoji": "😊",
    "screen_state": "cover",
    "book_title": "",
    "book_color": "파스텔 핑크",
    "user_name": "여행자",
    "angel_name": "루나",
    "page_count": 1,
    "bookmark_style": "🌸 벚꽃 압화 책갈피",
    "pending_sound": None,
    "mailbox": [],
    "heal_count": 0,
    "reading_active": False, "reading_elapsed_sec": 0, "last_tick": None,
    "reading_logs": [],
    "daily_notes": [],
    "selected_quote": None
}
for k, v in default_states.items():
    if k not in st.session_state:
        st.session_state[k] = v

if st.session_state.pending_sound:
    play_sound(st.session_state.pending_sound)
    st.session_state.pending_sound = None
BOOK_COLOR_ICONS = {
    "파스텔 핑크": "🩷 파스텔 핑크 양장본",
    "스카이 블루": "🩵 스카이 블루 양장본",
    "라벤더 퍼플": "💜 라벤더 퍼플 양장본",
    "민트 그린": "💚 민트 그린 양장본",
    "크림 베이지": "🤍 크림 베이지 양장본"
}

FLOWERS = {
    "프리지아 - 당신의 시작을 응원해": "🌼",
    "라벤더 - 침묵 속의 따뜻한 위로": "💜",
    "안개꽃 - 맑고 깨끗한 마음": "🤍",
    "해바라기 - 오직 당신을 바라봅니다": "🌻",
    "파란색 장미 - 포기하지 않으면 기적은 찾아온다": "💙",
    "수국 - 진심으로 이해하고 공감해": "💠",
    "백합 - 변치 않는 순수한 마음": "⚜️",
    "동백꽃 - 그 누구보다 당신을 소중히 여겨요": "🌺",
    "에키네시아 - 당신의 지친 마음을 치유해 줄게요": "🌸",
    "튤립 - 영원한 애정과 다정한 고백": "🌷"
}

SAMPLE_REPLIES = [
    ("익명의 새벽 독자", "프리지아 - 당신의 시작을 응원해", "오늘 하루도 무사히 건너오느라 정말 고생 많았어요. 당신의 내일은 오늘보다 조금 더 포근할 거예요."),
    ("창가 자리 이웃", "라벤더 - 침묵 속의 따뜻한 위로", "아무 말 하지 않아도 괜찮아요. 당신이 얼마나 애쓰고 있는지 바람도, 별빛도 다 알고 있답니다."),
    ("구름 위 산책자", "파란색 장미 - 포기하지 않으면 기적은 찾아온다", "지금 걷고 있는 길이 조금 느려 보여도 결국 당신만의 꽃밭에 닿을 거예요. 진심으로 응원해요!"),
    ("다정한 책갈피", "수국 - 진심으로 이해하고 공감해", "마음이 무거운 날엔 잠시 멈춰 서서 숨을 고르세요. 당신은 존재만으로도 충분히 소중한 사람입니다."),
    ("별빛 우체부", "동백꽃 - 그 누구보다 당신을 소중히 여겨요", "남들에게 건네는 다정함의 절반만이라도 오늘 밤엔 꼭 당신 자신에게 선물해 주세요."),
    ("햇살 한 조각", "에키네시아 - 당신의 지친 마음을 치유해 줄게요", "지친 어깨 위의 짐을 잠시 내려놓아도 괜찮아요. 오늘 밤은 포근한 꿈만 꾸길 바랄게요."),
    ("고요한 밤의 친구", "안개꽃 - 맑고 깨끗한 마음", "사소한 순간에도 따뜻함을 잃지 않는 당신 덕분에 세상이 조금 더 살 만해지는 것 같아요."),
    ("봄을 기다리는 시인", "튤립 - 영원한 애정과 다정한 고백", "당신이 오늘 흘린 땀과 마음의 흔적들이 모여 곧 눈부신 계절을 데려올 거예요."),
    ("달빛 도서관 사서", "백합 - 변치 않는 순수한 마음", "흔들리는 날이 있어도 괜찮아요. 뿌리 깊은 나무는 바람에 흔들릴 뿐 결코 꺾이지 않으니까요."),
    ("해바라기 정원사", "해바라기 - 오직 당신을 바라봅니다", "누가 뭐래도 저는 언제나 당신 편이에요. 오늘도 끝까지 버텨준 당신이 정말 자랑스럽습니다.")
]

LITERATURE_QUOTES = [
    {"mood": "평온함", "quote": "자세히 보아야 예쁘다. 오래 보아야 사랑스럽다. 너도 그렇다.", "author": "나태주, 시 <풀꽃>"},
    {"mood": "평온함", "quote": "햇살이 맑은 날에는 햇살이 맑아서 좋고, 비가 오는 날에는 비가 와서 좋다.", "author": "피천득, 수필 <인연>"},
    {"mood": "평온함", "quote": "나는 이제 너에게도 슬픔을 주겠다. 사랑보다 소중한 슬픔을 주겠다.", "author": "정호승, 시 <슬픔이 기쁨에게>"},
    {"mood": "우울함", "quote": "너무 맑고 초롱한 그 중 하나 별이여, 그대만큼 사랑스러운 사람을 본 일이 없다.", "author": "김남조, 시 <편지>"},
    {"mood": "우울함", "quote": "사람이 온다는 건 실은 어마어마한 일이다. 한 사람의 일생이 오기 때문이다.", "author": "정현종, 시 <방문객>"},
    {"mood": "우울함", "quote": "우리가 눈발이라면 허공에서 쭈빗쭈빗 흩날리는 진눈깨비는 되지 말자.", "author": "안도현, 시 <우리가 눈발이라면>"},
    {"mood": "불안함", "quote": "죽는 날까지 하늘을 우러러 한 점 부끄럼이 없기를, 잎새에 이는 바람에도 나는 괴로워했다.", "author": "윤동주, 시 <서시>"},
    {"mood": "불안함", "quote": "흔들리지 않고 피는 꽃이 어디 있으랴. 이 세상 그 어떤 아름다운 꽃들도 다 흔들리면서 피었나니.", "author": "도종환, 시 <흔들리며 피는 꽃>"},
    {"mood": "불안함", "quote": "별을 노래하는 마음으로 모든 죽어가는 것을 사랑해야지. 그리고 나한테 주어진 길을 걸어가야겠다.", "author": "윤동주, 시 <서시>"},
    {"mood": "무기력", "quote": "삶이 그대를 속일지라도 슬퍼하거나 노여워하지 말라. 우울한 날들을 견디면 믿으라, 기쁨의 날이 오리니.", "author": "알렉산드르 푸시킨 / 한국 애송 번역시"},
    {"mood": "무기력", "quote": "나는 나대로 너는 너대로, 각자의 속도로 피어나는 꽃이기에 늦는 법이란 없다.", "author": "한국 현대 서정 수필 발췌"},
    {"mood": "무기력", "quote": "어둠은 빛을 이길 수 없고, 작은 촛불 하나가 온 방의 어둠을 밀어낸다.", "author": "한국 현대 문학 산문 발췌"}
]

def check_special_letter():
    if st.session_state.page_count % 7 == 0:
        special_title = f"👑 [제 {st.session_state.page_count}쪽 완주] {st.session_state.user_name}님에게 보내는 일주일 스페셜 편지"
        already_sent = any(m["title"] == special_title for m in st.session_state.mailbox)
        if not already_sent:
            st.session_state.mailbox.insert(0, {
                "title": special_title,
                "sender": f"아기 천사 {st.session_state.angel_name}",
                "flower": "파란색 장미 - 포기하지 않으면 기적은 찾아온다",
                "content": f"사랑하는 {st.session_state.user_name}님! 벌써 책의 {st.session_state.page_count}페이지를 함께 채웠어요. 일주일 동안 지치고 힘든 순간도 있었을 텐데, 포기하지 않고 매일 자신과 타인에게 다정한 온기를 건네준 {st.session_state.user_name}님이 정말 자랑스러워요. 앞으로의 페이지들도 {st.session_state.angel_name}가 항상 곁에서 지켜줄게요!",
                "page": st.session_state.page_count,
                "is_special": True,
                "read": False
            })

if st.session_state.screen_state == "cover":
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        with st.container(border=True):
            st.caption(f"📖 제 {st.session_state.page_count} 쪽의 기록 · {BOOK_COLOR_ICONS[st.session_state.book_color]}")
            st.markdown("## \"너에게, 그리고 결국 나에게\"")
            st.caption("나에게_For Me")
            st.divider()
            display_title = st.session_state.book_title if st.session_state.book_title else "아직 제목이 정해지지 않은 나의 이야기"
            st.markdown(f"#### 『 {display_title} 』"); st.image("angel_flower.png", width=150)
            if st.session_state.book_title:
                st.write(f"🔖 꽂혀 있는 책갈피: **{st.session_state.bookmark_style}**")

        if not st.session_state.book_title:
            new_title = st.text_input("✨ 이 책의 제목을 직접 지어주세요", placeholder="예: 다정한 내일을 기다리는 기록")
            new_color = st.selectbox("🎨 책 표지 색깔을 골라주세요", list(BOOK_COLOR_ICONS.keys()))
            st.session_state.book_color = new_color

            if st.button("📖 1페이지 펼치기", use_container_width=True, type="primary"):
                st.session_state.book_title = new_title.strip() if new_title.strip() else "나에게 건네는 따뜻한 기록"
                st.session_state.screen_state = "welcome_note"
                st.session_state.pending_sound = "open"
                st.rerun()
        else:
            st.info(f"다시 오셨군요, **{st.session_state.user_name}님**! 책갈피를 열고 다음 페이지를 펼쳐볼까요?")
            if st.button(f"📖 책갈피 열고 제 {st.session_state.page_count + 1}쪽 펼치기", use_container_width=True, type="primary"):
                st.session_state.page_count += 1
                check_special_letter()
                st.session_state.screen_state = "open"
                st.session_state.pending_sound = "open"
                st.rerun()
elif st.session_state.screen_state == "welcome_note":
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        with st.container(border=True):
            st.markdown("#### 💌 첫 페이지를 연 당신에게 도착한 환영 쪽지")
            st.write("환영합니다, 다정한 여행자님.")
            st.write("타인에게 건네는 따뜻한 언어가 결국 나에게 돌아오는 치유의 공간 **<나에게_For Me>**에 오신 것을 진심으로 환영해요.")
            st.write("이 책 속에서 제가 다정하게 불러드릴 **당신의 이름(애칭)**과, 앞으로 당신의 곁을 지킬 작은 **아기 천사의 이름**을 지어주세요.")

        u_name = st.text_input("🌷 불리고 싶은 나의 이름 (애칭)", value="다정이")
        a_name = st.text_input("👼 아기 천사의 이름", value="루나")

        final_u = u_name.strip() if u_name.strip() else "다정이"
        final_a = a_name.strip() if a_name.strip() else "루나"

        if st.button(f"✨ {final_u}님, {final_a}와 함께 시작하기", use_container_width=True, type="primary"):
            st.session_state.user_name = final_u
            st.session_state.angel_name = final_a
            st.session_state.mailbox.append({
                "title": f"💌 {final_u}님의 첫 번째 페이지를 축하해요!",
                "sender": f"아기 천사 {final_a}",
                "flower": "프리지아 - 당신의 시작을 응원해",
                "content": f"안녕하세요, {final_u}님! 저는 앞으로 {final_u}님과 함께 이 책을 채워나갈 아기 천사 {final_a}예요. 오늘부터 우리 함께 다정한 말과 위로로 마음을 따뜻하게 가꾸어 보아요!",
                "page": 1,
                "is_special": False,
                "read": False
            })
            st.session_state.screen_state = "open"
            st.session_state.pending_sound = "click"
            st.rerun()

elif st.session_state.screen_state == "closed":
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        with st.container(border=True):
            st.caption(BOOK_COLOR_ICONS[st.session_state.book_color])
            st.subheader(f"📕 『 {st.session_state.book_title} 』"); st.image("angel_flower.png", width=150)
            st.write(f"오늘의 기록: **제 {st.session_state.page_count} 쪽** 완료 · 꽂힌 책갈피: **{st.session_state.bookmark_style}**")
            st.divider()
            st.info(f"\"{st.session_state.user_name}님, 당신의 하루는 그 자체로 충분히 아름다운 한 페이지였습니다. 덮어둔 책장 너머에서 {st.session_state.angel_name}가 언제든 다시 기다리고 있을게요.\"")

        if st.button("📖 책 표지 화면으로 돌아가기", use_container_width=True):
            st.session_state.screen_state = "cover"
            st.session_state.pending_sound = "click"
            st.rerun()
elif st.session_state.screen_state == "open":
    now = datetime.now(timezone(timedelta(hours=9)))
    is_day = 6 <= now.hour < 18
    is_xmas_date = (now.month == 12 and (now.day == 24 or now.day == 25))

    with st.sidebar:
        st.markdown(f"### 🌿 {st.session_state.user_name}님의 공간 설정")
        theme_mode = st.radio(
            "특별 테마",
            ["자동/일반", "🎄 크리스마스 스페셜"],
            index=1 if is_xmas_date else 0,
            horizontal=True
        )
        weather = st.selectbox("창밖의 날씨", ["☀️ 맑음", "🌧️ 비", "❄️ 눈"])
        if weather == "❄️ 눈":
            st.snow()

        st.divider()
        st.markdown("### 🎵 메인 공간 소리 플레이어")
        bgm_mode = st.selectbox(
            "소리 재생 모드",
            ["가사 없는 음악", "백색 소음", "혼합 재생(음악+백색소음 동시)", "끄기"]
        )

        melody_list = ["햇볕이 드는 아침", "바람이 머무는 오후", "별빛이 젖어드는 밤", "은하수를 건너는 왈츠", "복숭아꽃 흩날리는 무릉도원"]
        noise_list = ["빗소리", "풀벌레 소리", "바람 소리", "반딧불 소리", "장작불 소리"]

        if bgm_mode == "가사 없는 음악":
            sel_m = st.selectbox("가사 없는 음악 선택", melody_list)
            st.caption(f"🎶 재생 중: {sel_m}")
            st.audio(get_audio_source(sel_m), loop=True)
        elif bgm_mode == "백색 소음":
            sel_n = st.selectbox("백색 소음 선택", noise_list)
            st.caption(f"🍃 재생 중: {sel_n}")
            st.audio(get_audio_source(sel_n), loop=True)
        elif bgm_mode == "혼합 재생(음악+백색소음 동시)":
            sel_m = st.selectbox("1) 가사 없는 음악", melody_list)
            sel_n = st.selectbox("2) 백색 소음", noise_list)
            st.caption(f"✨ 혼합 재생: {sel_m} + {sel_n}")
            st.audio(get_audio_source(sel_m), loop=True)
            st.audio(get_audio_source(sel_n), loop=True)

        st.divider()
        unread_msgs = [m for m in st.session_state.mailbox if not m["read"]]
        read_msgs = [m for m in st.session_state.mailbox if m["read"]]

        st.markdown(f"### 📮 {st.session_state.user_name}님의 빨간 우체통")
        if unread_msgs:
            st.warning(f"💌 읽지 않은 새 편지가 **{len(unread_msgs)}통** 있어요!")
        else:
            st.caption("모든 편지를 따뜻하게 읽었어요.")

        mb_tab1, mb_tab2 = st.tabs([f"💌 안 읽음 ({len(unread_msgs)})", f"📂 읽음 보관함 ({len(read_msgs)})"])

        with mb_tab1:
            if not unread_msgs:
                st.write("새로 도착한 편지가 없습니다.")
            for idx, msg in enumerate(st.session_state.mailbox):
                if not msg["read"]:
                    with st.container(border=True):
                        st.markdown(f"**{msg['title']}**")
                        st.caption(f"보낸이: {msg['sender']} | {msg['flower']}")
                        st.write(msg['content'])
                        if st.button("✅ 다 읽었어요 (보관함으로 이동)", key=f"read_btn_{idx}"):
                            st.session_state.mailbox[idx]["read"] = True
                            st.session_state.pending_sound = "click"
                            st.rerun()

        with mb_tab2:
            if not read_msgs:
                st.write("보관된 편지가 아직 없습니다.")
            for msg in read_msgs:
                with st.expander(f"📄 {msg['title']} ({msg['page']}쪽)"):
                    st.caption(f"보낸이: {msg['sender']} | 꽃말: {msg['flower']}")
                    st.write(msg["content"])
         st.divider()
         st.markdown("### 🔄 전체 · 부분 초기화")
         reset_opt = st.selectbox(
            "초기화할 항목을 선택하세요",
            [
                "✨ 전체 초기화 (책 표지부터 처음처럼 시작)",
                "👼 아기 천사 배경·의상·소품만 초기화",
                "📮 빨간 우체통 편지함만 비우기",
                "🩹 언어의 온도 치유 횟수만 초기화",
                "📖 문학 명언·독서 시간·감상평만 초기화",
                "🌙 오늘의 마음 조각 한 줄 일기만 초기화"
            ]
        )
        if st.button("🗑️ 선택한 항목 초기화 실행", use_container_width=True):
            if "전체 초기화" in reset_opt:
                for k in list(st.session_state.keys()):
                    del st.session_state[k]
            elif "아기 천사" in reset_opt:
                st.session_state.saved_bg_place = "포근한 구름방"
                st.session_state.saved_season = "🌸 봄 의상"
                st.session_state.saved_outfit = "봄-포근한 파스텔 니트와 면바지"
                st.session_state.saved_acc = ["기본 날개", "기본 천사링"]
            elif "우체통" in reset_opt:
                st.session_state.mailbox = []
            elif "언어의 온도" in reset_opt:
                st.session_state.heal_count = 0
            elif "독서" in reset_opt:
                st.session_state.selected_quote = None
                st.session_state.reading_active = False
                st.session_state.reading_elapsed_sec = 0
                st.session_state.last_tick = None
                st.session_state.reading_logs = []
            elif "마음 조각" in reset_opt:
                st.session_state.daily_notes = []
            st.rerun()


    is_xmas = (theme_mode == "🎄 크리스마스 스페셜")
    time_label = "☀️ 포근한 낮" if is_day else "🌙 고요한 밤"
    badge_text = "🎄 Merry Christmas 스페셜 에디션" if is_xmas else f"{time_label} · {weather}"

    with st.container(border=True):
        h_col1, h_col2 = st.columns([3, 1])
        with h_col1:
            st.markdown(f"#### 나에게_For Me | 『 {st.session_state.book_title} 』")
            st.write(f"📖 **제 {st.session_state.page_count} 쪽** · {badge_text}")
        with h_col2:
            st.markdown(f"**{now.strftime('%Y년 %m월 %d일')}**")
            st.caption(now.strftime('%p %I:%M'))

    angel_col1, angel_col2 = st.columns([1.2, 1.8])

    with angel_col1:
        st.markdown(f"#### 👼 {st.session_state.angel_name} 꾸미기")
        bg_places = ["포근한 구름방", "햇살 도서관", "별빛 정원", "시원한 해변", "고즈넉한 한옥 마루"]
        bg_place = st.selectbox("배경 테마", bg_places, index=bg_places.index(st.session_state.saved_bg_place))
        st.session_state.saved_bg_place = bg_place

        seasons = ["🌸 봄 의상", "☀️ 여름 의상", "🍂 가을 의상", "❄️ 겨울 의상", "🌙 잠옷"]
        season_cat = st.selectbox("의상 계절/분류", seasons, index=seasons.index(st.session_state.saved_season))
        st.session_state.saved_season = season_cat
        wardrobe = {
            "🌸 봄 의상": ["봄-포근한 파스텔 니트와 면바지", "봄-하늘하늘한 꽃무늬 원피스", "봄-단정한 트렌치코트와 긴바지", "봄-산뜻한 가디건과 롱스커트", "봄-캐주얼한 셔츠와 청바지"],
            "☀️ 여름 의상": ["여름-시원한 반팔과 반바지", "여름-하늘하늘한 민소매 원피스", "여름-마린룩 세일러 반팔 세트", "여름-통풍 잘되는 린넨 셔츠와 반바지", "여름-발랄한 멜빵 반바지 세트"],
            "🍂 가을 의상": ["가을-따뜻한 베이지 니트 조끼와 셔츠", "가을-차분한 체크 자켓과 긴바지", "가을-포근한 맨투맨과 코듀로이 바지", "가을-우아한 니트 원피스", "가을-클래식 더플코트와 긴바지"],
            "❄️ 겨울 의상": ["겨울-두꺼운 롱패딩과 기모 긴바지", "겨울-포근한 양털 플리스와 긴바지", "겨울-따뜻한 울 코트와 터틀넥 니트", "겨울-귀여운 누빔 패딩 점퍼 세트", "겨울-눈사람 스웨터와 두툼한 긴바지"],
            "🌙 잠옷": ["잠옷-시원한 반팔 반바지", "잠옷-하늘하늘 원피스 잠옷", "잠옷-포근한 긴팔 긴바지"]
        }

        outfits = wardrobe[season_cat]
        def_out_idx = outfits.index(st.session_state.saved_outfit) if st.session_state.saved_outfit in outfits else 0
        selected_outfit = st.selectbox("의상 선택", outfits, index=def_out_idx)
        st.session_state.saved_outfit = selected_outfit

        accessories = st.multiselect(
            "소품 중복 착용 (여러 개 선택 가능)",
            ["기본 날개", "기본 천사링", "반짝이는 하트", "앙증맞은 새싹", "동글동글 독서 안경", "향기로운 꽃 화관", "포근한 목도리", "따뜻한 비니", "벙어리 장갑", "귀여운 크로스백"],
            default=st.session_state.saved_acc
        )
        st.session_state.saved_acc = accessories

        

    with angel_col2:
        bg_emojis = {
            "포근한 구름방": "☁️✨🛋️",
            "햇살 도서관": "📚🌞🕯️",
            "별빛 정원": "🌌🌷🌿",
            "시원한 해변": "🌊🐚🏖️",
            "고즈넉한 한옥 마루": "🏯🌕🍵"
        }
        acc_icons = {
            "기본 날개": "🪽", "기본 천사링": "😇", "반짝이는 하트": "💖", "앙증맞은 새싹": "🌱",
            "동글동글 독서 안경": "👓", "향기로운 꽃 화관": "💐", "포근한 목도리": "🧣",
            "따뜻한 비니": "🧶", "벙어리 장갑": "🧤", "귀여운 크로스백": "👜"
        }
        worn_icons = " ".join([acc_icons[a] for a in accessories]) if accessories else "✨"
        angel_avatar = "📖👼📖" if st.session_state.reading_active else ("🎅👼🎄" if is_xmas else "👼")

        if st.session_state.reading_active:
            angel_speech = f"{st.session_state.user_name}님이 집중해서 책을 읽고 있네요! 저 {st.session_state.angel_name}도 조용히 옆에서 함께 책장을 넘기고 있어요."
        elif is_xmas:
            angel_speech = f"메리 크리스마스, {st.session_state.user_name}님! 반짝이는 트리 아래에서 오늘도 따뜻한 온기를 나누어요."
        else:
            angel_speech = f"{st.session_state.user_name}님, {bg_place}에서 '{selected_outfit}' 차림으로 {st.session_state.user_name}님을 기다리고 있었어요! 오늘 하루는 어땠나요?"

        with st.container(border=True):
            st.caption(f"{bg_emojis[bg_place]} {bg_place} · {weather}")
            img_file = "angel_pray.png" if st.session_state.reading_active else ("angel_christmas.png" if is_xmas else "angel_flower.png"); st.image(img_file, width=180)
            st.write(f"**착용 소품:** {worn_icons}")
            st.success(f"💬 **{st.session_state.angel_name}:** \"{angel_speech}\"")

    tab1, tab2, tab3, tab4 = st.tabs([
        "💌 오늘도 수고한 너에게",
        "🩹 언어의 온도",
        "📖 마음의 문장 & 아기 천사와의 독서",
        "🌙 오늘의 마음 조각"
    ])

    with tab1:
        st.info(f"💌 **안내 쪽지:** {st.session_state.user_name}님, 거창하지 않아도 괜찮아요. 오늘 하루를 버텨낸 낯선 '너'에게 짧은 온기와 꽃말을 담아 보내보세요. {st.session_state.user_name}님을 위한 다정한 답장도 곧 우체통에 도착할 거예요.")

        c1, c2 = st.columns([1.5, 1])
        with c1:
            letter_text = st.text_area("✍️ 익명의 누군가에게 건네는 따뜻한 한마디", placeholder="예: 오늘 하루도 정말 애썼어. 네가 걸어가는 모든 길을 진심으로 응원해!", height=130)
            selected_flower = st.selectbox("💐 함께 보낼 꽃과 꽃말 선택", list(FLOWERS.keys()))
        with c2:
            wrap_color = st.selectbox("🎁 포장지 색상 (5종)", ["크림 화이트 포장지", "로즈 핑크 포장지", "스카이 블루 포장지", "크래프트 빈티지 포장지", "라벤더 퍼플 포장지"])
            ribbon_color = st.selectbox("🎀 리본 색상 (5종)", ["샴페인 골드 리본", "버건디 레드 리본", "피치 코랄 리본", "포레스트 그린 리본", "네이비 실크 리본"])
            with st.container(border=True):
                st.write(f"**꽃다발 미리보기:** {FLOWERS[selected_flower]} {selected_flower}")
                st.write(f"**포장:** {wrap_color} + {ribbon_color}")

        b_col1, b_col2 = st.columns(2)
        with b_col1:
            if st.button("📮 우체통에 편지와 꽃다발 넣기", use_container_width=True, type="primary"):
                if letter_text.strip():
                    sender, r_flower, r_content = random.choice(SAMPLE_REPLIES)
                    st.session_state.mailbox.insert(0, {
                        "title": f"🌸 {st.session_state.user_name}님에게 도착한 꽃말 편지",
                        "sender": sender,
                        "flower": r_flower,
                        "content": f"{st.session_state.user_name}님에게, {r_content}",
                        "page": st.session_state.page_count,
                        "is_special": False,
                        "read": False
                    })
                    st.session_state.pending_sound = "click"
                    st.success(f"✨ {st.session_state.user_name}님의 따뜻한 편지가 배달되었어요! 왼쪽 사이드바 우체통에 새 답장이 도착했습니다!")
                    st.rerun()
                else:
                    st.warning(f"{st.session_state.user_name}님, 짧은 한 줄이라도 편지 내용을 적어주세요!")
        with b_col2:
            if st.button("👑 7일 완주 스페셜 편지 시연", use_container_width=True):
                st.session_state.mailbox.insert(0, {
                    "title": f"👑 [일주일 완주 기념] {st.session_state.user_name}님에게 보내는 스페셜 편지",
                    "sender": f"아기 천사 {st.session_state.angel_name}",
                    "flower": "파란색 장미 - 포기하지 않으면 기적은 찾아온다",
                    "content": f"사랑하는 {st.session_state.user_name}님! 일주일 동안 매일 마음을 돌보고 다정한 언어를 나누어 주셔서 정말 감사해요. {st.session_state.user_name}님이 건넨 따뜻한 마음들이 모여 이렇게 눈부신 일주일을 만들었답니다!",
                    "page": st.session_state.page_count,
                    "is_special": True,
                    "read": False
                })
                st.session_state.pending_sound = "click"
                st.rerun()

    with tab2:
        st.info(f"🩹 **안내 쪽지:** {st.session_state.user_name}님, 말의 온도는 마음의 넓이를 바꿉니다. 상처를 주는 말의 심리적 고통 누적량(정적분 넓이)과 따뜻한 말로 바꿨을 때 피어나는 긍정 지수(정서적 안정감)의 변화를 두 그래프로 확인해 보세요. 직접 따뜻한 말로 고쳐 쓰며 그래프의 넓이와 색깔을 따뜻하게 변화시킬 수 있어요!")

        in_col1, in_col2 = st.columns(2)
        with in_col1:
            hurt_text = st.text_input("💔 상처가 되었던 말 (또는 스스로를 자책했던 말)", value="넌 왜 이것밖에 못 해? 정말 한심해.")
        with in_col2:
            kind_text = st.text_input("💛 다정하고 따뜻한 말로 고쳐 쓰기", placeholder="예: 처음이라 서툰 것뿐이야. 충분히 잘하고 있어!")

        if st.button("✨ 따뜻한 언어로 마음 치유하기 (그래프 변화)", type="primary"):
            if kind_text.strip():
                st.session_state.heal_count += 1
                st.session_state.pending_sound = "click"
                st.rerun()
            else:
                st.warning(f"{st.session_state.user_name}님, 따뜻한 말로 고쳐 쓴 문장을 입력해 주세요!")

        h = st.session_state.heal_count
        decay_factor = np.exp(-0.35 * h)
        t = np.linspace(0, 10, 300)

        f_pain = 10 * decay_factor * np.exp(-0.2 * t)
        pain_area = np.trapezoid(f_pain, t)
        pain_derivative_t2 = -2.0 * decay_factor * np.exp(-0.4)

        g_pos = (10 - 8 * decay_factor) * (1 - np.exp(-0.3 * t))
        pos_area = np.trapezoid(g_pos, t)

        pain_colors = ["#2C2C54", "#474787", "#706FD3", "#F78FB3", "#F8A5C2", "#FAD390"]
        cur_pain_color = pain_colors[min(h, len(pain_colors) - 1)]

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2))

        ax1.plot(t, f_pain, color=cur_pain_color, linewidth=2.5)
        ax1.fill_between(t, f_pain, color=cur_pain_color, alpha=0.55)
        ax1.set_title(f"심리적 고통 누적량 (정적분 넓이: {pain_area:.2f})", fontsize=10, fontweight="bold")
        ax1.set_xlabel("시간 t (일)")
        ax1.set_ylabel("고통 강도 f(t)")
        ax1.set_ylim(0, 11)
        ax1.grid(True, linestyle="--", alpha=0.4)

        ax2.plot(t, g_pos, color="#FF7675", linewidth=2.5)
        ax2.fill_between(t, g_pos, color="#FFEAA7", alpha=0.75)
        ax2.set_title(f"긍정 지수·정서 안정감 (누적 넓이: {pos_area:.2f})", fontsize=10, fontweight="bold")
        ax2.set_xlabel("시간 t (일)")
        ax2.set_ylabel("안정감 지수 g(t)")
        ax2.set_ylim(0, 11)
        ax2.grid(True, linestyle="--", alpha=0.4)

        plt.tight_layout(pad=2.5)
        st.pyplot(fig)

        m_col1, m_col2, m_col3 = st.columns(3)
        m_col1.metric("다정한 말 변환 횟수", f"{h} 회")
        m_col2.metric("남은 상처 정적분 넓이 ∫f(t)dt", f"{pain_area:.2f}", delta=f"{pain_area - 43.23:.2f}")
        m_col3.metric("t=2 시점 상처 변화율 f'(2)", f"{pain_derivative_t2:.2f} /일")
        st.caption(f"📐 **미적분 해석:** {st.session_state.user_name}님이 상처 주는 말을 따뜻한 말로 바꿀 때마다 정적분 구간에서의 누적 상처 넓이가 축소되고, 도함수 f'(t)의 절댓값이 완만해지며 정서적 안정감 곡선 아래 면적이 확장됩니다.")
    with tab3:
        st.subheader("📚 오늘의 한국 문학 명언 처방전")
        q_col1, q_col2 = st.columns([2, 1])
        with q_col1:
            mood_sel = st.radio("지금 느끼는 마음의 온도를 골라주세요", ["평온함", "우울함", "불안함", "무기력"], horizontal=True)
        with q_col2:
            if st.button("🎲 감정에 맞는 문학 구절 뽑기", use_container_width=True):
                candidates = [q for q in LITERATURE_QUOTES if q["mood"] == mood_sel]
                st.session_state.selected_quote = random.choice(candidates)
                st.session_state.pending_sound = "click"
                st.rerun()

        if st.session_state.selected_quote is None:
            st.session_state.selected_quote = LITERATURE_QUOTES[0]

        sq = st.session_state.selected_quote
        with st.container(border=True):
            st.markdown(f"#### \"{sq['quote']}\"")
            st.caption(f"— {sq['author']} (#{sq['mood']})")

        st.divider()
        st.subheader(f"👼 {st.session_state.angel_name}와 함께하는 집중 독서 & 몰입 극댓값 분석")
        st.success(f"🤍 **{st.session_state.user_name}님이 책장을 넘기며 집중할 때 {st.session_state.angel_name}도 함께 책을 읽고, {st.session_state.user_name}님이 잠시 숨을 고르며 휴식할 때 {st.session_state.angel_name}도 곁에서 함께 쉽니다. {st.session_state.user_name}님은 결코 혼자가 아니에요, 언제나 {st.session_state.angel_name}가 함께합니다.**")

        r_aud_col1, r_aud_col2 = st.columns(2)
        with r_aud_col1:
            read_audio_mode = st.selectbox(
                "🎧 독서 집중 오디오 모드",
                ["가사 없는 클래식 악기", "독서 백색 소음", "혼합 재생(클래식+백색소음 동시)", "끄기"]
            )
        classic_list = ["따뜻한 피아노", "잔잔한 플루트", "부드러운 클래식 기타", "포근한 첼로", "차분한 하프"]
        read_noise_list = ["창밖의 빗소리", "조용한 도서관", "장작불 소리", "숲속 바람 소리", "사각사각 연필 쓰는 소리"]

        with r_aud_col2:
            if read_audio_mode == "가사 없는 클래식 악기":
                c_inst = st.selectbox("클래식 악기 선택", classic_list)
                st.audio(get_audio_source(c_inst), loop=True)
            elif read_audio_mode == "독서 백색 소음":
                r_ns = st.selectbox("독서 백색 소음 선택", read_noise_list)
                st.audio(get_audio_source(r_ns), loop=True)
            elif read_audio_mode == "혼합 재생(클래식+백색소음 동시)":
                c_inst = st.selectbox("클래식 악기", classic_list)
                r_ns = st.selectbox("독서 백색 소음", read_noise_list)
                st.audio(get_audio_source(c_inst), loop=True)
                st.audio(get_audio_source(r_ns), loop=True)

        rd_col1, rd_col2 = st.columns([1, 1.3])
        with rd_col1:
            multiplier = 1
            btn_label = "⏸️ 잠시 숨 고르기 (휴식 전환 및 결과 확인)" if st.session_state.reading_active else f"📖 {st.session_state.angel_name}와 독서 시작하기"
            if st.button(btn_label, use_container_width=True, type="primary"):
                st.session_state.reading_active = not st.session_state.reading_active
                st.session_state.last_tick = time.time() if st.session_state.reading_active else None
                st.session_state.pending_sound = "click"
                st.rerun()

            if st.button("🔄 스톱워치 0분 초기화", use_container_width=True):
                st.session_state.reading_active = False
                st.session_state.reading_elapsed_sec = 0
                st.session_state.last_tick = None
                st.session_state.pending_sound = "click"
                st.rerun()

            @st.fragment(run_every=1)
            def stopwatch_display():
                if st.session_state.reading_active and st.session_state.last_tick:
                    now_t = time.time()
                    st.session_state.reading_elapsed_sec += (now_t - st.session_state.last_tick) * multiplier
                    st.session_state.last_tick = now_t
                total_sec = int(st.session_state.reading_elapsed_sec)
                mins, secs = divmod(total_sec, 60)
                status_txt = "📖 집중 독서 중..." if st.session_state.reading_active else "☕ 휴식 중 (결과 산출 완료)"
                st.markdown(f"### ⏱️ {mins:02d}분 {secs:02d}초")
                st.caption(status_txt)

            stopwatch_display()
            target_min = min(90.0, round(st.session_state.reading_elapsed_sec / 60.0, 1))

            if not st.session_state.reading_active and target_min > 0:
                cur_stability = -0.04 * (target_min - 45)**2 + 95
                cur_rate = -0.08 * (target_min - 45)
                st.metric("현재 정서 안정감 H(t)", f"{cur_stability:.1f} 점", delta=f"순간변화율 H'(t) = {cur_rate:+.2f}")
                st.caption("📐 **미분 극댓값 분석:** 도함수 H'(t) = 0이 되는 **t = 45분** 지점에서 정서적 안정감과 독서 몰입도가 극댓값(95점)에 도달하며, 이후에는 피로 누적으로 H'(t) < 0이 되어 짧은 휴식을 권장합니다.")
            elif st.session_state.reading_active:
                st.info("독서를 마치고 **[휴식 전환]** 버튼을 누르면 정서 안정감 수치가 계산됩니다!")
            else:
                st.caption("독서 시작 버튼을 눌러 스톱워치를 작동해 보세요.")

        with rd_col2:
            t_read = np.linspace(0, 90, 200)
            h_curve = -0.04 * (t_read - 45)**2 + 95
            fig_r, ax_r = plt.subplots(figsize=(6, 3.3))
            ax_r.plot(t_read, h_curve, color="#6C5CE7", linewidth=2.5, label="정서 안정감 H(t)")
            ax_r.scatter([45], [95], color="#FF7675", s=80, zorder=5, label="극댓값 (t=45분, H'(45)=0)")
            if not st.session_state.reading_active and target_min > 0:
                cur_s = -0.04 * (target_min - 45)**2 + 95
                ax_r.scatter([target_min], [cur_s], color="#00B894", s=90, zorder=6, label=f"측정 결과 ({target_min}분)")
            ax_r.set_title("독서 시간 t에 따른 정서적 안정감 H(t) & 극댓값", fontsize=10, fontweight="bold")
            ax_r.set_xlabel("독서 시간 t (분)")
            ax_r.set_ylabel("정서 안정감 H(t)")
            ax_r.legend(fontsize=8)
            ax_r.grid(True, linestyle="--", alpha=0.4)
            plt.tight_layout(pad=2.0)
            st.pyplot(fig_r)

        with st.expander("📝 오늘 읽은 책 감상평 남기기"):
            rc1, rc2, rc3 = st.columns([2, 1, 1])
            book_in = rc1.text_input("책 제목", placeholder="예: 아몬드 / 윤동주 시집")
            cat_in = rc2.selectbox("카테고리", ["시", "소설", "에세이", "인문/심리", "기타"])
            star_in = rc3.selectbox("별점", ["⭐⭐⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐", "⭐⭐", "⭐"])
            rev_in = st.text_input("한 줄 감상평", placeholder="마음에 남은 문장이나 느낌을 기록해 보세요.")
            if st.button("📚 독서 기록 저장"):
                if book_in.strip():
                    st.session_state.reading_logs.insert(0, {
                        "book": book_in, "cat": cat_in, "star": star_in,
                        "min": target_min, "review": rev_in
                    })
                    st.session_state.pending_sound = "click"
                    st.rerun()

        for log in st.session_state.reading_logs:
            st.markdown(f"- **[{log['cat']}] 《{log['book']}》** ({log['min']}분 독서) {log['star']} — *{log['review']}*")

    with tab4:
        st.subheader(f"💬 {st.session_state.user_name}님의 하루 한 줄 기록")
        emojis_10 = ["😊", "😆", "😐", "🤔", "🥰", "😢", "😭", "😱", "🤯", "😡"]
        sel_emoji = st.radio("오늘 하루를 대표하는 표정 스티커를 골라주세요", emojis_10, horizontal=True)
        one_line = st.text_input("오늘의 한 줄 일기", placeholder=f"{st.session_state.user_name}님의 오늘 하루를 한 문장으로 남겨보세요.")

        if st.button("✨ 오늘의 한 줄 남기기", type="primary"):
            if one_line.strip():
                st.session_state.daily_notes.insert(0, {
                    "page": st.session_state.page_count,
                    "time": now.strftime("%Y-%m-%d %H:%M"),
                    "emoji": sel_emoji,
                    "text": one_line
                })
                st.session_state.pending_sound = "click"
                st.success(f"👼 **{st.session_state.angel_name}:** \"{st.session_state.user_name}님, 오늘도 정말 고생 많았어요. {st.session_state.user_name}님이 남긴 오늘의 한 줄이 내일을 살아갈 따뜻한 힘이 될 거예요. 🤍\"")
                st.rerun()
            else:
                st.warning(f"{st.session_state.user_name}님, 한 줄 일기 내용을 입력해 주세요!")

        for note in st.session_state.daily_notes:
            with st.container(border=True):
                st.caption(f"👼 {st.session_state.angel_name}의 기록 보관함 · 제 {note['page']} 쪽 · {note['time']}")
                st.markdown(f"### {note['emoji']}  \"{note['text']}\"")

    st.divider()
    end_c1, end_c2 = st.columns([2, 1])
    with end_c1:
        bm_choice = st.selectbox(
            "🔖 오늘의 페이지에 꽂아둘 책갈피를 선택하세요",
            ["🌸 벚꽃 압화 책갈피", "🎀 붉은 실크 리본 책갈피", "🌙 초승달 금속 책갈피", "🍀 네잎클로버 투명 책갈피", "🪶 하얀 깃털 책갈피"]
        )
    with end_c2:
        st.write("")
        if st.button("📕 책갈피 고정하고 책 덮기", use_container_width=True, type="primary"):
            st.session_state.bookmark_style = bm_choice
            st.session_state.screen_state = "closed"
            st.session_state.pending_sound = "close"
            st.rerun()

















