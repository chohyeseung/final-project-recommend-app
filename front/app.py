import streamlit as st
import requests
import os

FASTAPI_URL = os.getenv("FASTAPI_URL", "http://localhost:8000")

MBTI_TYPES = [
    "INTJ", "INTP", "ENTJ", "ENTP",
    "INFJ", "INFP", "ENFJ", "ENFP",
    "ISTJ", "ISFJ", "ESTJ", "ESFJ",
    "ISTP", "ISFP", "ESTP", "ESFP",
]

MBTI_INFO = {
    "INTJ": {"nickname": "전략가", "color": "#4A90D9", "trait": "독립적 · 전략적 · 분석적"},
    "INTP": {"nickname": "논리학자", "color": "#7B68EE", "trait": "혁신적 · 분석적 · 이론가"},
    "ENTJ": {"nickname": "통솔자", "color": "#E74C3C", "trait": "결단력 · 리더십 · 추진력"},
    "ENTP": {"nickname": "변론가", "color": "#E67E22", "trait": "도전적 · 영리함 · 호기심"},
    "INFJ": {"nickname": "옹호자", "color": "#27AE60", "trait": "통찰력 · 이상주의 · 공감"},
    "INFP": {"nickname": "중재자", "color": "#16A085", "trait": "감성적 · 이상 추구 · 창의"},
    "ENFJ": {"nickname": "선도자", "color": "#2ECC71", "trait": "카리스마 · 영감 · 배려"},
    "ENFP": {"nickname": "활동가", "color": "#F39C12", "trait": "열정적 · 창의적 · 자유로움"},
    "ISTJ": {"nickname": "현실주의자", "color": "#34495E", "trait": "성실 · 신뢰 · 체계적"},
    "ISFJ": {"nickname": "수호자", "color": "#3498DB", "trait": "헌신 · 보호 · 따뜻함"},
    "ESTJ": {"nickname": "경영자", "color": "#C0392B", "trait": "실용적 · 관리 · 조직력"},
    "ESFJ": {"nickname": "집정관", "color": "#1ABC9C", "trait": "배려 · 사교적 · 협력"},
    "ISTP": {"nickname": "장인", "color": "#7F8C8D", "trait": "분석적 · 실용적 · 독립적"},
    "ISFP": {"nickname": "모험가", "color": "#E91E63", "trait": "감성 · 유연 · 예술적"},
    "ESTP": {"nickname": "사업가", "color": "#FF5722", "trait": "행동파 · 에너지 · 현실적"},
    "ESFP": {"nickname": "연예인", "color": "#FF9800", "trait": "즉흥적 · 활기참 · 사교적"},
}

# ── 페이지 설정 ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CareerMBTI | 직업 추천",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── 전역 CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── 기본 초기화 ── */
#MainMenu, footer, header { visibility: hidden; }

/* ── 앱 배경 (다크 그라디언트) ── */
.stApp {
    background: linear-gradient(160deg, #0b0c1e 0%, #0d1535 55%, #1a0c3a 100%);
    font-family: 'Segoe UI', 'Apple SD Gothic Neo', sans-serif;
}

/* ── 흰 텍스트 기본값 ── */
.stMarkdown p, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3,
.stMarkdown span, .stMarkdown div { color: inherit; }

/* ── 입력 레이블 ── */
label, .stSlider label, .stSelectbox label {
    color: rgba(255,255,255,0.85) !important;
    font-size: 0.95rem !important;
    font-weight: 500 !important;
}
.stSlider [data-testid="stThumbValue"] { color: white !important; }

/* ── 추천 버튼 ── */
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    border: none;
    padding: 0.9rem 1.5rem;
    border-radius: 50px;
    font-size: 1.05rem;
    font-weight: 700;
    cursor: pointer;
    letter-spacing: 0.5px;
    box-shadow: 0 8px 25px rgba(102,126,234,0.4);
    transition: all 0.2s ease;
    margin-top: 0.5rem;
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 35px rgba(102,126,234,0.6);
}

/* ── 섹션 구분자 ── */
hr { border-color: rgba(255,255,255,0.08); }

/* ── expander ── */
.streamlit-expanderHeader {
    background: rgba(255,255,255,0.05) !important;
    border-radius: 12px !important;
    color: white !important;
}
.streamlit-expanderContent {
    background: rgba(255,255,255,0.03) !important;
    border-radius: 0 0 12px 12px !important;
}

/* ── progress bar ── */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
}
</style>
""", unsafe_allow_html=True)


# ── 헬퍼 함수 ────────────────────────────────────────────────────────────────
def score_color(score: float) -> str:
    if score >= 80:
        return "#4CAF50"
    if score >= 65:
        return "#2196F3"
    if score >= 50:
        return "#FF9800"
    return "#F44336"


def score_label(score: float) -> str:
    if score >= 85:
        return "매우 높음"
    if score >= 70:
        return "높음"
    if score >= 55:
        return "보통"
    return "낮음"


def call_api(mbti, leadership, creativity, presentation, social):
    payload = {
        "mbti": mbti,
        "leadership": leadership,
        "creativity": creativity,
        "presentation": presentation,
        "social": social,
    }
    resp = requests.post(f"{FASTAPI_URL}/recommend", json=payload, timeout=15)
    resp.raise_for_status()
    return resp.json()


def render_score_circle(score: float, size: int = 120):
    color = score_color(score)
    label = score_label(score)
    st.markdown(f"""
    <div style="display:flex; flex-direction:column; align-items:center; gap:6px;">
      <div style="
        width:{size}px; height:{size}px; border-radius:50%;
        background: conic-gradient({color} {score * 3.6:.0f}deg, #e8e8f0 0deg);
        display:flex; align-items:center; justify-content:center;
        box-shadow: 0 0 0 8px white, 0 8px 30px rgba(0,0,0,0.15);
        position:relative;
      ">
        <div style="
          width:{size - 22}px; height:{size - 22}px; border-radius:50%;
          background:white; display:flex; flex-direction:column;
          align-items:center; justify-content:center;
        ">
          <span style="font-size:1.6rem; font-weight:900; color:{color}; line-height:1;">{score:.0f}</span>
          <span style="font-size:0.65rem; color:#999; margin-top:2px;">/ 100</span>
        </div>
      </div>
      <span style="font-size:0.8rem; font-weight:600; color:{color}; background:{color}18;
                   padding:2px 10px; border-radius:20px;">{label}</span>
    </div>
    """, unsafe_allow_html=True)


def render_pill(text: str, color: str = "#667eea"):
    st.markdown(f"""
    <span style="
      display:inline-block; padding:0.35rem 0.9rem;
      border-radius:50px; font-size:0.82rem; font-weight:600;
      margin:0.2rem; background:{color}18; color:{color};
      border:1.5px solid {color}44;
    ">{text}</span>
    """, unsafe_allow_html=True)


def render_similar_card(job: dict):
    color = score_color(job["score"])
    st.markdown(f"""
    <div style="
      background:white; border-radius:16px; padding:1.1rem 0.8rem;
      text-align:center; border:2px solid #f0f0fa;
      box-shadow: 0 4px 15px rgba(0,0,0,0.08);
    ">
      <div style="font-size:1.8rem; margin-bottom:0.3rem;">{job['emoji']}</div>
      <div style="font-size:0.85rem; font-weight:700; color:#1a1a2e; margin-bottom:0.4rem;">{job['name']}</div>
      <div style="font-size:1.1rem; font-weight:800; color:{color};">{job['score']:.0f}점</div>
      <div style="font-size:0.7rem; color:{color}; background:{color}15;
                  border-radius:20px; padding:1px 8px; margin-top:4px; display:inline-block;">
        {score_label(job['score'])}
      </div>
    </div>
    """, unsafe_allow_html=True)


def render_rank_bar(job_name: str, emoji: str, score: float, rank: int, is_top: bool = False):
    color = score_color(score)
    bg = "#fff8f0" if is_top else "white"
    border = f"2px solid {color}" if is_top else "1px solid #f0f0f5"
    st.markdown(f"""
    <div style="
      background:{bg}; border:{border}; border-radius:12px;
      padding:0.5rem 0.8rem; margin-bottom:0.4rem;
      display:flex; align-items:center; gap:0.6rem;
    ">
      <span style="font-size:0.8rem; font-weight:700; color:#999; width:18px; text-align:center;">
        {'🥇' if rank == 1 else ('🥈' if rank == 2 else ('🥉' if rank == 3 else str(rank)))}
      </span>
      <span style="font-size:1.1rem;">{emoji}</span>
      <span style="flex:1; font-size:0.87rem; font-weight:{'700' if is_top else '500'}; color:#1a1a2e;">
        {job_name}
      </span>
      <div style="width:45%; background:#f0f0f8; border-radius:6px; overflow:hidden; height:10px;">
        <div style="width:{score}%; height:100%;
                    background:linear-gradient(90deg,{color},{'#764ba2' if is_top else color});
                    border-radius:6px;"></div>
      </div>
      <span style="font-size:0.87rem; font-weight:700; color:{color}; width:38px; text-align:right;">
        {score:.0f}
      </span>
    </div>
    """, unsafe_allow_html=True)


# ── 메인 헤더 ─────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; padding:2.5rem 0 1.5rem 0;">
  <div style="font-size:0.75rem; letter-spacing:4px; text-transform:uppercase;
              color:rgba(255,255,255,0.4); margin-bottom:0.8rem; font-weight:600;">
    CAREER ANALYSIS SYSTEM
  </div>
  <h1 style="font-size:3rem; font-weight:900; color:white; margin:0;
             text-shadow: 0 0 40px rgba(102,126,234,0.6); letter-spacing:-1px;">
    🎯 MBTI 직업 추천
  </h1>
  <p style="font-size:1.05rem; color:rgba(255,255,255,0.55); margin-top:0.6rem; font-weight:400;">
    MBTI 유형과 4가지 성향 점수를 분석하여 당신에게 맞는 직업을 추천해 드립니다
  </p>
</div>
""", unsafe_allow_html=True)

# ── 2열 레이아웃 ──────────────────────────────────────────────────────────────
left, right = st.columns([1, 1.4], gap="large")

# ─────── 왼쪽: 입력 폼 ───────────────────────────────────────────────────────
with left:
    st.markdown("""
    <div style="
      background:rgba(255,255,255,0.06); backdrop-filter:blur(20px);
      border:1px solid rgba(255,255,255,0.12); border-radius:24px; padding:2rem;
    ">
    """, unsafe_allow_html=True)

    # MBTI 선택
    st.markdown("""
    <p style="font-size:0.7rem; letter-spacing:2.5px; text-transform:uppercase;
              color:rgba(255,255,255,0.4); font-weight:600; margin-bottom:0.3rem;">
      📌 MBTI 유형 선택
    </p>
    """, unsafe_allow_html=True)

    mbti = st.selectbox(
        "MBTI 유형",
        MBTI_TYPES,
        label_visibility="collapsed",
    )

    # MBTI 정보 카드
    info = MBTI_INFO[mbti]
    st.markdown(f"""
    <div style="
      background:{info['color']}18; border:1.5px solid {info['color']}40;
      border-radius:14px; padding:0.7rem 1rem; margin-bottom:1.2rem;
      display:flex; align-items:center; gap:0.8rem;
    ">
      <span style="font-size:1.5rem; font-weight:900; color:{info['color']};">{mbti}</span>
      <div>
        <div style="font-size:0.95rem; font-weight:700; color:rgba(255,255,255,0.9);">{info['nickname']}</div>
        <div style="font-size:0.78rem; color:rgba(255,255,255,0.5);">{info['trait']}</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # 성향 슬라이더
    st.markdown("""
    <p style="font-size:0.7rem; letter-spacing:2.5px; text-transform:uppercase;
              color:rgba(255,255,255,0.4); font-weight:600; margin-bottom:0.5rem;">
      🧭 성향 분석
    </p>
    """, unsafe_allow_html=True)

    SKILL_LABELS = {
        1: "매우 낮음",
        2: "낮음",
        3: "보통",
        4: "높음",
        5: "매우 높음",
    }

    leadership = st.slider(
        "👔 리더십 수준",
        min_value=1, max_value=5, value=3,
        help="조직이나 팀을 이끌고 방향을 제시하는 능력",
        format="%d",
    )
    st.caption(f"현재 수준: **{SKILL_LABELS[leadership]}** ({leadership}/5)")

    creativity = st.slider(
        "💡 창의성 수준",
        min_value=1, max_value=5, value=3,
        help="새로운 아이디어를 떠올리고 문제를 창의적으로 해결하는 능력",
    )
    st.caption(f"현재 수준: **{SKILL_LABELS[creativity]}** ({creativity}/5)")

    presentation = st.slider(
        "🎤 발표 자신감",
        min_value=1, max_value=5, value=3,
        help="사람들 앞에서 의견을 전달하고 발표하는 자신감",
    )
    st.caption(f"현재 수준: **{SKILL_LABELS[presentation]}** ({presentation}/5)")

    social = st.slider(
        "🤝 사교성 수준",
        min_value=1, max_value=5, value=3,
        help="사람들과 어울리고 소통하는 것을 즐기는 정도",
    )
    st.caption(f"현재 수준: **{SKILL_LABELS[social]}** ({social}/5)")

    st.markdown("<br>", unsafe_allow_html=True)
    clicked = st.button("🔍  직업 추천 받기", use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # 안내 문구
    st.markdown("""
    <div style="text-align:center; padding:0.8rem; margin-top:0.8rem;">
      <p style="font-size:0.75rem; color:rgba(255,255,255,0.3);">
        💡 추천 결과는 MBTI 적합도(40점) + 성향 점수(60점)를 합산하여 산출됩니다
      </p>
    </div>
    """, unsafe_allow_html=True)


# ─────── 오른쪽: 결과 패널 ───────────────────────────────────────────────────
with right:
    if not clicked:
        # 초기 안내 화면
        st.markdown("""
        <div style="
          background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.1);
          border-radius:24px; padding:3rem 2rem; text-align:center; height:100%;
          display:flex; flex-direction:column; justify-content:center; align-items:center;
        ">
          <div style="font-size:4rem; margin-bottom:1rem;">✨</div>
          <h3 style="color:white; font-size:1.4rem; margin-bottom:0.5rem; font-weight:700;">
            나에게 맞는 직업은 무엇일까?
          </h3>
          <p style="color:rgba(255,255,255,0.45); font-size:0.92rem; line-height:1.7; max-width:320px;">
            왼쪽 폼에서 MBTI 유형을 선택하고<br>4가지 성향 점수를 입력한 뒤<br>
            <strong style="color:rgba(255,255,255,0.7);">직업 추천 받기</strong> 버튼을 눌러보세요.
          </p>
          <div style="margin-top:2rem; display:flex; gap:0.8rem; flex-wrap:wrap; justify-content:center;">
            <span style="background:rgba(102,126,234,0.15); color:#a0b4ff; padding:0.3rem 0.8rem; border-radius:20px; font-size:0.78rem;">14가지 직업 분석</span>
            <span style="background:rgba(118,75,162,0.15); color:#c8a4ff; padding:0.3rem 0.8rem; border-radius:20px; font-size:0.78rem;">MBTI + 성향 복합 분석</span>
            <span style="background:rgba(39,174,96,0.15); color:#7dd8a0; padding:0.3rem 0.8rem; border-radius:20px; font-size:0.78rem;">적합도 점수 제공</span>
            <span style="background:rgba(52,152,219,0.15); color:#7ec8f0; padding:0.3rem 0.8rem; border-radius:20px; font-size:0.78rem;">역량 분석 포함</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

    else:
        with st.spinner("성향 데이터를 분석하는 중..."):
            try:
                result = call_api(mbti, leadership, creativity, presentation, social)
            except requests.exceptions.ConnectionError:
                st.error("❌ 추천 서버에 연결할 수 없습니다. FastAPI 백엔드가 실행 중인지 확인해 주세요.")
                st.stop()
            except Exception as e:
                st.error(f"❌ 오류가 발생했습니다: {e}")
                st.stop()

        # ── 상단: 추천 직업 메인 카드 ──────────────────────────────────────────
        top_job = result["top_job"]
        emoji = result["emoji"]
        score = result["score"]
        mbti_score = result["mbti_score"]
        skill_score = result["skill_score"]
        col_info, col_score = st.columns([2.5, 1])

        with col_info:
            st.markdown(f"""
            <div style="
              background:white; border-radius:24px; padding:1.8rem 2rem;
              box-shadow:0 20px 50px rgba(0,0,0,0.35);
            ">
              <div style="font-size:0.72rem; letter-spacing:2px; text-transform:uppercase;
                          color:#a0a0c0; font-weight:600; margin-bottom:0.5rem;">
                🎯 추천 직업
              </div>
              <div style="font-size:2.4rem; margin-bottom:0.3rem;">{emoji}</div>
              <h2 style="font-size:1.9rem; font-weight:900; color:#0f0e2e; margin:0 0 0.6rem 0; line-height:1.1;">
                {top_job}
              </h2>
              <div style="
                display:inline-block; padding:0.25rem 0.9rem; border-radius:20px;
                background:rgba(102,126,234,0.12); color:#667eea;
                font-size:0.8rem; font-weight:700; margin-bottom:1rem;
              ">{mbti} · {MBTI_INFO[mbti]['nickname']}</div>
              <p style="font-size:0.9rem; color:#555; line-height:1.6; margin:0;">
                {result['description']}
              </p>
            </div>
            """, unsafe_allow_html=True)

        with col_score:
            st.markdown("""
            <div style="
              background:white; border-radius:24px; padding:1.8rem 1rem;
              box-shadow:0 20px 50px rgba(0,0,0,0.35); text-align:center;
              height:100%; display:flex; flex-direction:column; justify-content:center; align-items:center;
            ">
              <div style="font-size:0.68rem; letter-spacing:2px; color:#a0a0c0; font-weight:600; margin-bottom:0.7rem; text-transform:uppercase;">
                적합도
              </div>
            """, unsafe_allow_html=True)
            render_score_circle(score, size=110)
            st.markdown("""
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)

        # ── 점수 분석 상세 ──────────────────────────────────────────────────────
        st.markdown(f"""
        <div style="
          background:white; border-radius:20px; padding:1.4rem 1.8rem;
          box-shadow:0 10px 30px rgba(0,0,0,0.2); margin-bottom:0.8rem;
        ">
          <div style="font-size:0.72rem; letter-spacing:2px; text-transform:uppercase;
                      color:#a0a0c0; font-weight:600; margin-bottom:0.9rem;">📊 점수 분석</div>
          <div style="display:flex; gap:1rem; align-items:stretch;">
            <div style="flex:1; background:#f5f7ff; border-radius:14px; padding:1rem; text-align:center;">
              <div style="font-size:0.75rem; color:#667eea; font-weight:600; margin-bottom:0.4rem;">MBTI 적합도</div>
              <div style="font-size:1.8rem; font-weight:900; color:#4A4AFF;">{mbti_score:.0f}</div>
              <div style="font-size:0.68rem; color:#aaa;">/ 40점</div>
              <div style="margin-top:0.5rem; background:#e0e6ff; border-radius:6px; height:6px; overflow:hidden;">
                <div style="width:{mbti_score/40*100:.0f}%; height:100%; background:linear-gradient(90deg,#667eea,#764ba2);"></div>
              </div>
            </div>
            <div style="flex:1; background:#f5fff8; border-radius:14px; padding:1rem; text-align:center;">
              <div style="font-size:0.75rem; color:#2ECC71; font-weight:600; margin-bottom:0.4rem;">성향 적합도</div>
              <div style="font-size:1.8rem; font-weight:900; color:#27AE60;">{skill_score:.0f}</div>
              <div style="font-size:0.68rem; color:#aaa;">/ 60점</div>
              <div style="margin-top:0.5rem; background:#d0f0dc; border-radius:6px; height:6px; overflow:hidden;">
                <div style="width:{skill_score/60*100:.0f}%; height:100%; background:linear-gradient(90deg,#2ECC71,#27AE60);"></div>
              </div>
            </div>
            <div style="flex:1; background:#fff8f0; border-radius:14px; padding:1rem; text-align:center;">
              <div style="font-size:0.75rem; color:#E67E22; font-weight:600; margin-bottom:0.4rem;">종합 적합도</div>
              <div style="font-size:1.8rem; font-weight:900; color:#E67E22;">{score:.0f}</div>
              <div style="font-size:0.68rem; color:#aaa;">/ 100점</div>
              <div style="margin-top:0.5rem; background:#ffe0c0; border-radius:6px; height:6px; overflow:hidden;">
                <div style="width:{score}%; height:100%; background:linear-gradient(90deg,#E67E22,#C0392B);"></div>
              </div>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        # ── 추천 이유 ────────────────────────────────────────────────────────────
        st.markdown(f"""
        <div style="
          background:white; border-radius:20px; padding:1.4rem 1.8rem;
          box-shadow:0 10px 30px rgba(0,0,0,0.2); margin-bottom:0.8rem;
        ">
          <div style="font-size:0.72rem; letter-spacing:2px; text-transform:uppercase;
                      color:#a0a0c0; font-weight:600; margin-bottom:0.7rem;">💬 추천 이유</div>
          <p style="font-size:0.92rem; color:#333; line-height:1.75; margin:0;
                    border-left:3px solid #667eea; padding-left:1rem;">
            {result['reason']}
          </p>
        </div>
        """, unsafe_allow_html=True)

        # ── 필요 역량 ────────────────────────────────────────────────────────────
        competencies = result["competencies"]
        colors = ["#667eea", "#764ba2", "#E74C3C", "#27AE60", "#E67E22"]
        pills_html = "".join(
            f"""<span style="
              display:inline-block; padding:0.4rem 1rem; border-radius:50px;
              font-size:0.83rem; font-weight:600; margin:0.25rem;
              background:{colors[i % len(colors)]}18; color:{colors[i % len(colors)]};
              border:1.5px solid {colors[i % len(colors)]}44;
            ">✓ {c}</span>"""
            for i, c in enumerate(competencies)
        )
        st.markdown(f"""
        <div style="
          background:white; border-radius:20px; padding:1.4rem 1.8rem;
          box-shadow:0 10px 30px rgba(0,0,0,0.2); margin-bottom:0.8rem;
        ">
          <div style="font-size:0.72rem; letter-spacing:2px; text-transform:uppercase;
                      color:#a0a0c0; font-weight:600; margin-bottom:0.8rem;">⚡ 필요 핵심 역량</div>
          <div>{pills_html}</div>
        </div>
        """, unsafe_allow_html=True)

        # ── 유사 직업 ────────────────────────────────────────────────────────────
        st.markdown("""
        <div style="
          background:white; border-radius:20px; padding:1.4rem 1.8rem;
          box-shadow:0 10px 30px rgba(0,0,0,0.2); margin-bottom:0.8rem;
        ">
          <div style="font-size:0.72rem; letter-spacing:2px; text-transform:uppercase;
                      color:#a0a0c0; font-weight:600; margin-bottom:0.9rem;">🔗 비슷하게 잘 맞는 직업</div>
        </div>
        """, unsafe_allow_html=True)

        sim_cols = st.columns(3)
        for i, sim in enumerate(result["similar_jobs"]):
            with sim_cols[i]:
                render_similar_card(sim)

        # ── 전체 직업 순위 ────────────────────────────────────────────────────────
        st.markdown("<div style='height:0.4rem'></div>", unsafe_allow_html=True)
        with st.expander("📈 전체 직업 적합도 순위 보기", expanded=False):
            all_scores = result["all_scores"]
            # JOB_PROFILES에서 emoji 매핑
            JOB_EMOJIS = {
                "기업가": "💼", "마케터": "📣", "변호사": "⚖️", "교사": "📚",
                "심리상담사": "🧠", "기자": "📰", "PD": "🎬", "디자이너": "🎨",
                "개발자": "💻", "데이터 분석가": "📊", "연구원": "🔬",
                "승무원": "✈️", "인사담당자": "👥", "서비스 기획자(PM)": "📋",
            }
            st.markdown("<div style='height:0.3rem'></div>", unsafe_allow_html=True)
            for rank, (job_name, job_score) in enumerate(all_scores.items(), 1):
                render_rank_bar(
                    job_name,
                    JOB_EMOJIS.get(job_name, "🔹"),
                    job_score,
                    rank,
                    is_top=(rank == 1),
                )

        # 구분선 + 재분석 안내
        st.markdown("""
        <div style="text-align:center; padding:0.8rem; margin-top:0.2rem;">
          <p style="font-size:0.75rem; color:rgba(255,255,255,0.3);">
            다른 입력으로 재분석하려면 왼쪽에서 값을 수정하고 버튼을 다시 눌러보세요
          </p>
        </div>
        """, unsafe_allow_html=True)
