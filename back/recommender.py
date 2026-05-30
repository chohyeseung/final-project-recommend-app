from typing import Dict, List

MBTI_DESCRIPTIONS = {
    "INTJ": {"nickname": "전략가", "desc": "독립적이고 전략적인 사색가"},
    "INTP": {"nickname": "논리학자", "desc": "혁신적이고 분석적인 이론가"},
    "ENTJ": {"nickname": "통솔자", "desc": "대담하고 결단력 있는 리더"},
    "ENTP": {"nickname": "변론가", "desc": "영리하고 도전적인 사상가"},
    "INFJ": {"nickname": "옹호자", "desc": "깊은 통찰력을 가진 이상주의자"},
    "INFP": {"nickname": "중재자", "desc": "이상을 추구하는 감성적 사색가"},
    "ENFJ": {"nickname": "선도자", "desc": "카리스마 있는 영감을 주는 리더"},
    "ENFP": {"nickname": "활동가", "desc": "열정적이고 창의적인 자유로운 영혼"},
    "ISTJ": {"nickname": "현실주의자", "desc": "신뢰할 수 있는 성실한 관리자"},
    "ISFJ": {"nickname": "수호자", "desc": "헌신적이고 따뜻한 보호자"},
    "ESTJ": {"nickname": "경영자", "desc": "체계적이고 실용적인 관리자"},
    "ESFJ": {"nickname": "집정관", "desc": "배려심 깊고 사교적인 협력자"},
    "ISTP": {"nickname": "장인", "desc": "분석적이고 실용적인 문제 해결사"},
    "ISFP": {"nickname": "모험가", "desc": "유연하고 감성적인 예술가"},
    "ESTP": {"nickname": "사업가", "desc": "현실적이고 에너지 넘치는 행동파"},
    "ESFP": {"nickname": "연예인", "desc": "즉흥적이고 활기차며 사교적인 유형"},
}

# 각 직업별 MBTI 선호도와 역량 가중치를 정의
# mbti_prefs: 각 알파벳에 대한 선호 점수 (0-10), 두 쌍 합이 클수록 해당 차원이 중요
# skill_weights: leadership/creativity/presentation/social 각각의 가중치
JOB_PROFILES = {
    "기업가": {
        "emoji": "💼",
        "description": (
            "혁신적인 아이디어로 새로운 비즈니스를 창조하고, 조직과 비전을 이끄는 창업가입니다. "
            "불확실한 환경 속에서도 도전을 즐기며 새로운 가치를 만들어냅니다."
        ),
        "mbti_prefs": {"E": 8, "I": 4, "N": 8, "S": 4, "T": 7, "F": 5, "J": 6, "P": 6},
        "skill_weights": {"leadership": 8, "creativity": 7, "presentation": 6, "social": 5},
        "reason_template": (
            "{mbti} 유형의 전략적 사고와 추진력이 새로운 사업을 개척하는 기업가 정신과 깊이 공명합니다. "
            "불확실한 비즈니스 환경에서 방향을 설정하고 팀을 이끄는 역할에서 두각을 나타냅니다."
        ),
        "competencies": ["전략적 사고", "비즈니스 감각", "리더십", "위기 관리", "네트워킹"],
    },
    "마케터": {
        "emoji": "📣",
        "description": (
            "소비자의 심리를 꿰뚫어 보고 창의적인 전략으로 브랜드와 제품을 성장시키는 전문가입니다. "
            "데이터 분석과 감성적 스토리텔링을 동시에 활용합니다."
        ),
        "mbti_prefs": {"E": 9, "I": 3, "N": 8, "S": 4, "T": 5, "F": 7, "J": 5, "P": 7},
        "skill_weights": {"leadership": 5, "creativity": 8, "presentation": 7, "social": 8},
        "reason_template": (
            "{mbti} 유형의 사람 중심적 사고와 창의적 감각이 소비자 심리를 이해하고 "
            "임팩트 있는 마케팅 캠페인을 기획·실행하는 데 결정적인 강점이 됩니다."
        ),
        "competencies": ["소비자 심리 분석", "창의적 기획", "트렌드 감지", "스토리텔링", "데이터 활용"],
    },
    "변호사": {
        "emoji": "⚖️",
        "description": (
            "법률 전문 지식을 바탕으로 의뢰인의 권리를 수호하고 복잡한 법적 분쟁을 해결하는 법조인입니다. "
            "논리와 설득의 예술을 구사합니다."
        ),
        "mbti_prefs": {"E": 8, "I": 4, "N": 7, "S": 6, "T": 9, "F": 3, "J": 9, "P": 3},
        "skill_weights": {"leadership": 7, "creativity": 5, "presentation": 9, "social": 6},
        "reason_template": (
            "{mbti} 유형의 체계적이고 논리적인 사고방식이 복잡한 법률 문제를 분석하고 "
            "설득력 있게 주장을 펼치는 변호사 업무와 완벽하게 부합합니다."
        ),
        "competencies": ["논리적 추론", "법률 지식", "발표·설득력", "문서 작성", "위기 대처"],
    },
    "교사": {
        "emoji": "📚",
        "description": (
            "지식과 가치관을 체계적으로 전달하며 미래 세대의 성장을 이끄는 교육 전문가입니다. "
            "학생 한 명 한 명의 가능성을 발견하고 이끌어냅니다."
        ),
        "mbti_prefs": {"E": 7, "I": 5, "N": 6, "S": 7, "T": 5, "F": 9, "J": 8, "P": 4},
        "skill_weights": {"leadership": 6, "creativity": 5, "presentation": 8, "social": 9},
        "reason_template": (
            "{mbti} 유형의 강한 공감 능력과 교육적 사명감이 학생들의 성장을 인내심 있게 "
            "이끄는 교사 역할과 깊이 맞닿아 있습니다."
        ),
        "competencies": ["의사소통", "인내심", "학생 이해 능력", "교수법 설계", "갈등 조정"],
    },
    "심리상담사": {
        "emoji": "🧠",
        "description": (
            "내면의 갈등과 심리적 어려움을 겪는 이들의 이야기에 귀 기울이고 치유를 돕는 정신건강 전문가입니다. "
            "사람의 마음을 읽는 깊은 공감 능력이 핵심입니다."
        ),
        "mbti_prefs": {"E": 5, "I": 8, "N": 8, "S": 4, "T": 4, "F": 10, "J": 7, "P": 5},
        "skill_weights": {"leadership": 3, "creativity": 5, "presentation": 3, "social": 8},
        "reason_template": (
            "{mbti} 유형의 깊은 감수성과 사람을 이해하는 직관이 내담자의 마음속 이야기를 들어주고 "
            "심리적 회복을 안내하는 상담사 역할에 가장 잘 맞습니다."
        ),
        "competencies": ["공감 능력", "적극적 경청", "심리학 지식", "감정 조절", "비밀 보장"],
    },
    "기자": {
        "emoji": "📰",
        "description": (
            "사회 곳곳의 사실과 진실을 발굴하고 검증하여 대중에게 정확한 정보를 전달하는 저널리스트입니다. "
            "끊임없이 질문하고 탐구하는 것을 멈추지 않습니다."
        ),
        "mbti_prefs": {"E": 8, "I": 4, "N": 8, "S": 4, "T": 7, "F": 6, "J": 4, "P": 8},
        "skill_weights": {"leadership": 5, "creativity": 8, "presentation": 8, "social": 7},
        "reason_template": (
            "{mbti} 유형의 탐구적 호기심과 민첩한 상황 판단력이 현장을 누비며 진실을 발굴하고 "
            "설득력 있게 전달하는 기자 업무에 강한 적합성을 보입니다."
        ),
        "competencies": ["취재 능력", "글쓰기", "팩트 체크", "네트워킹", "빠른 판단력"],
    },
    "PD": {
        "emoji": "🎬",
        "description": (
            "방송·미디어 콘텐츠를 기획하고 연출하여 대중에게 감동과 정보를 선사하는 크리에이터입니다. "
            "아이디어를 현실로 만드는 비전가입니다."
        ),
        "mbti_prefs": {"E": 7, "I": 5, "N": 9, "S": 3, "T": 6, "F": 7, "J": 6, "P": 7},
        "skill_weights": {"leadership": 8, "creativity": 10, "presentation": 6, "social": 6},
        "reason_template": (
            "{mbti} 유형의 풍부한 상상력과 비전 제시 능력이 감동적인 콘텐츠를 기획하고 "
            "제작팀을 이끌어 완성도 높은 방송을 만드는 PD 역할에 최적화되어 있습니다."
        ),
        "competencies": ["창의적 기획", "팀 리더십", "연출 능력", "트렌드 감각", "스토리텔링"],
    },
    "디자이너": {
        "emoji": "🎨",
        "description": (
            "시각적 언어로 메시지를 전달하고 사용자 경험을 설계하는 크리에이터입니다. "
            "아름다움과 기능성을 동시에 추구하며 세상을 더 멋지게 만듭니다."
        ),
        "mbti_prefs": {"E": 5, "I": 7, "N": 9, "S": 4, "T": 5, "F": 7, "J": 4, "P": 8},
        "skill_weights": {"leadership": 3, "creativity": 10, "presentation": 6, "social": 4},
        "reason_template": (
            "{mbti} 유형의 자유로운 상상력과 심미적 감수성이 독창적인 시각적 표현으로 "
            "메시지를 전달하는 디자이너 업무에서 강하게 빛을 발합니다."
        ),
        "competencies": ["시각적 감각", "창의성", "디자인 툴 활용", "사용자 중심 사고", "트렌드 감각"],
    },
    "개발자": {
        "emoji": "💻",
        "description": (
            "논리적 사고로 소프트웨어를 설계하고 구현하여 복잡한 기술적 문제를 우아하게 해결하는 기술 전문가입니다. "
            "코드로 세상을 바꿉니다."
        ),
        "mbti_prefs": {"E": 4, "I": 8, "N": 7, "S": 6, "T": 9, "F": 3, "J": 7, "P": 6},
        "skill_weights": {"leadership": 3, "creativity": 7, "presentation": 2, "social": 2},
        "reason_template": (
            "{mbti} 유형의 강한 논리적 사고와 깊은 집중력이 복잡한 기술적 문제를 "
            "체계적으로 분석하고 최적의 솔루션을 구현하는 개발자 역할과 탁월하게 맞습니다."
        ),
        "competencies": ["논리적 사고", "프로그래밍", "문제 해결", "집중력", "지속적 학습"],
    },
    "데이터 분석가": {
        "emoji": "📊",
        "description": (
            "방대한 데이터에서 의미 있는 인사이트를 추출하고 비즈니스 전략을 뒷받침하는 데이터 전문가입니다. "
            "숫자 속에서 이야기를 발견합니다."
        ),
        "mbti_prefs": {"E": 4, "I": 8, "N": 7, "S": 7, "T": 9, "F": 3, "J": 8, "P": 4},
        "skill_weights": {"leadership": 3, "creativity": 5, "presentation": 5, "social": 2},
        "reason_template": (
            "{mbti} 유형의 분석적이고 꼼꼼한 성향이 복잡한 데이터 속에서 숨겨진 패턴을 발견하고 "
            "의사결정을 지원하는 데이터 분석가 역할에 탁월한 적합성을 보입니다."
        ),
        "competencies": ["통계 분석", "데이터 시각화", "SQL/Python", "비판적 사고", "비즈니스 이해"],
    },
    "연구원": {
        "emoji": "🔬",
        "description": (
            "특정 분야의 최전선에서 새로운 지식을 탐구하고 학문과 기술의 경계를 넓히는 지식 탐험가입니다. "
            "깊이 있는 사고와 끈기 있는 탐구를 즐깁니다."
        ),
        "mbti_prefs": {"E": 3, "I": 9, "N": 8, "S": 4, "T": 8, "F": 4, "J": 6, "P": 7},
        "skill_weights": {"leadership": 2, "creativity": 8, "presentation": 3, "social": 2},
        "reason_template": (
            "{mbti} 유형의 깊은 탐구심과 지적 호기심, 집중력이 한 분야를 끝까지 파고들어 "
            "새로운 지식을 창출하는 연구원 역할에 가장 이상적으로 맞아떨어집니다."
        ),
        "competencies": ["분석적 사고", "논문 작성", "실험 설계", "집중력", "전문 지식 축적"],
    },
    "승무원": {
        "emoji": "✈️",
        "description": (
            "항공기 내에서 승객의 안전을 책임지고 최고의 서비스로 쾌적한 비행 경험을 선사하는 서비스 전문가입니다. "
            "세계와 소통하며 다양한 사람들을 만납니다."
        ),
        "mbti_prefs": {"E": 9, "I": 3, "N": 5, "S": 8, "T": 4, "F": 8, "J": 6, "P": 7},
        "skill_weights": {"leadership": 4, "creativity": 3, "presentation": 8, "social": 10},
        "reason_template": (
            "{mbti} 유형의 활기차고 타인 지향적인 성향이 다양한 문화권의 승객들에게 최상의 서비스와 "
            "안전한 비행을 제공하는 승무원 역할과 완벽하게 어우러집니다."
        ),
        "competencies": ["서비스 마인드", "대인 커뮤니케이션", "응급 대처", "외국어 능력", "체력·정신력"],
    },
    "인사담당자": {
        "emoji": "👥",
        "description": (
            "조직의 가장 중요한 자산인 사람을 발굴·육성하고 건강한 기업 문화를 설계하는 HR 전문가입니다. "
            "사람과 조직을 연결하는 가교 역할을 합니다."
        ),
        "mbti_prefs": {"E": 8, "I": 4, "N": 7, "S": 6, "T": 5, "F": 9, "J": 8, "P": 4},
        "skill_weights": {"leadership": 6, "creativity": 4, "presentation": 6, "social": 9},
        "reason_template": (
            "{mbti} 유형의 뛰어난 사람 이해 능력과 체계적인 업무 방식이 "
            "우수한 인재를 선발하고 조직의 화합과 성장을 이끄는 HR 담당자 역할에 잘 맞습니다."
        ),
        "competencies": ["인재 발굴", "조직 문화 관리", "대인 커뮤니케이션", "갈등 조정", "노동법 이해"],
    },
    "서비스 기획자(PM)": {
        "emoji": "📋",
        "description": (
            "사용자의 불편함을 발굴하고 이를 해결하는 제품·서비스를 기획하며 팀을 이끄는 제품 전략가입니다. "
            "비즈니스와 기술 사이의 가교 역할을 합니다."
        ),
        "mbti_prefs": {"E": 7, "I": 5, "N": 8, "S": 5, "T": 7, "F": 7, "J": 8, "P": 5},
        "skill_weights": {"leadership": 8, "creativity": 8, "presentation": 7, "social": 7},
        "reason_template": (
            "{mbti} 유형의 균형 잡힌 사고방식과 전략적 통찰이 사용자 니즈를 파악하고 "
            "팀 간 협업을 조율하며 제품의 방향성을 설정하는 PM 역할에 적합합니다."
        ),
        "competencies": ["사용자 리서치", "데이터 기반 의사결정", "이해관계자 관리", "프로젝트 관리", "전략적 사고"],
    },
}


def _mbti_score(user_mbti: str, mbti_prefs: Dict) -> float:
    """MBTI 적합도 점수 계산 (0~40점)"""
    pairs = [("E", "I"), ("N", "S"), ("T", "F"), ("J", "P")]
    score, max_score = 0.0, 0.0
    for pos, neg in pairs:
        p_val = mbti_prefs.get(pos, 5)
        n_val = mbti_prefs.get(neg, 5)
        max_score += max(p_val, n_val)
        score += p_val if pos in user_mbti else n_val
    return (score / max_score * 40) if max_score else 20.0


def _skill_score(skills: Dict, skill_weights: Dict) -> float:
    """성향 점수 계산 (0~60점), 1~5 입력을 0~1로 정규화"""
    total_w = sum(skill_weights.values())
    if not total_w:
        return 30.0
    raw = sum(((skills[sk] - 1) / 4) * w for sk, w in skill_weights.items())
    return (raw / total_w) * 60


def get_recommendation(
    mbti: str,
    leadership: int,
    creativity: int,
    presentation: int,
    social: int,
) -> Dict:
    mbti = mbti.upper()
    skills = {
        "leadership": leadership,
        "creativity": creativity,
        "presentation": presentation,
        "social": social,
    }

    scores = {}
    for job, profile in JOB_PROFILES.items():
        ms = _mbti_score(mbti, profile["mbti_prefs"])
        ss = _skill_score(skills, profile["skill_weights"])
        total = round(min(100.0, ms + ss), 1)
        scores[job] = {"total": total, "mbti_score": round(ms, 1), "skill_score": round(ss, 1)}

    ranked = sorted(scores.items(), key=lambda x: x[1]["total"], reverse=True)
    top_job, top_data = ranked[0]
    profile = JOB_PROFILES[top_job]

    mbti_info = MBTI_DESCRIPTIONS.get(mbti, {"nickname": mbti, "desc": ""})
    reason = profile["reason_template"].format(mbti=f"{mbti}({mbti_info['nickname']})")

    strengths = []
    if leadership >= 4:
        strengths.append("강한 리더십")
    if creativity >= 4:
        strengths.append("높은 창의성")
    if presentation >= 4:
        strengths.append("뛰어난 발표력")
    if social >= 4:
        strengths.append("활발한 사교성")
    if strengths:
        reason += f" 특히, {', '.join(strengths)}이(가) 이 직업에서 핵심 강점으로 작용할 것입니다."

    return {
        "top_job": top_job,
        "emoji": profile["emoji"],
        "score": top_data["total"],
        "mbti_score": top_data["mbti_score"],
        "skill_score": top_data["skill_score"],
        "description": profile["description"],
        "reason": reason,
        "competencies": profile["competencies"],
        "similar_jobs": [
            {
                "name": job,
                "emoji": JOB_PROFILES[job]["emoji"],
                "score": data["total"],
            }
            for job, data in ranked[1:4]
        ],
        "all_scores": {job: data["total"] for job, data in ranked},
    }
