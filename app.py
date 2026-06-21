from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple

import streamlit as st


# ============================================================
# 정신줄 케어 MVP
# - 실제 계정번호/카드번호/비밀번호 입력·저장 없음
# - 금융거래·계정 제어 없음
# - 사고 유형 예비분류 + 복구 체크리스트 + 보호자 공유 + 기관 안내
# ============================================================

st.set_page_config(
    page_title="정신줄 케어 MVP",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# -----------------------------
# Data
# -----------------------------
INCIDENT_KEYWORDS: Dict[str, List[str]] = {
    "부정결제": ["결제", "카드", "해외", "인출", "청구", "승인", "환불", "이중결제", "자동결제"],
    "계정탈취": ["계정", "비밀번호", "로그인", "접속", "세션", "털", "도용", "해킹"],
    "지인 확산": ["지인", "친구", "가족", "메시지", "dm", "DM", "보낸 적", "전송", "공유"],
    "스미싱": ["문자", "링크", "택배", "청첩장", "부고", "스미싱", "URL", "url"],
    "악성앱 의심": ["앱", "설치", "원격", "악성", "권한", "휴대폰", "pc", "PC", "파일"],
    "구독 피해": ["구독", "OTT", "ott", "AI", "ai", "영상편집", "클라우드", "앱스토어", "플레이스토어"],
}

INCIDENT_ORDER = ["부정결제", "계정탈취", "지인 확산", "스미싱", "악성앱 의심", "구독 피해"]

EXAMPLE_INPUTS = [
    "해외에서 제 카드 결제 이력이 문자로 날아왔어요",
    "제가 보낸 적 없는 메시지가 지인에게 갔어요",
    "AI 구독 서비스에서 모르는 결제가 여러 번 됐어요",
    "이상한 앱을 누른 뒤 계정이 털린 것 같아요",
]


@dataclass(frozen=True)
class CheckCategory:
    icon: str
    chips: List[str]
    actions: List[str]


CATEGORY_GUIDE: Dict[str, CheckCategory] = {
    "이메일·로그인 허브": CheckCategory(
        icon="✉️",
        chips=["N사 메일", "K사 메일", "G사 메일", "O사 메일", "기타 이메일"],
        actions=[
            "주 이메일 비밀번호 변경",
            "2단계 인증 설정 확인",
            "최근 로그인 기록 확인",
            "외부 연결 앱 해제",
            "다른 서비스와 비밀번호 재사용 여부 확인",
        ],
    ),
    "SNS·메신저": CheckCategory(
        icon="💬",
        chips=["M사 SNS", "K사 메신저", "X", "N사 밴드", "기타 커뮤니티"],
        actions=[
            "비밀번호 변경",
            "로그인 세션 전체 종료",
            "지인에게 피해 확산 주의 알림",
            "본인이 보내지 않은 메시지 확인",
            "연결 앱 권한 해제",
        ],
    ),
    "금융·결제": CheckCategory(
        icon="💳",
        chips=["신용카드", "체크카드", "은행계좌", "간편결제", "해외결제", "자동결제"],
        actions=[
            "카드사 고객센터에 즉시 연락해 일시정지·해외결제 차단 요청",
            "최근 승인 내역과 미청구 내역 확인",
            "청구보류·이의제기 절차 확인",
            "카드 재발급 여부 판단",
            "간편결제 저장 카드 점검",
        ],
    ),
    "구독·OTT·쇼핑": CheckCategory(
        icon="🛒",
        chips=["OTT", "쇼핑몰", "배달앱", "앱스토어", "클라우드", "유료 구독"],
        actions=[
            "최근 결제 내역 확인",
            "저장 결제수단 확인",
            "구독 해지 여부 확인",
            "환불·이의제기 경로 확인",
            "비밀번호 변경",
        ],
    ),
    "생성형 AI·업무도구": CheckCategory(
        icon="🧠",
        chips=["A사 AI 구독", "C사 영상편집", "문서도구", "협업툴", "디자인툴"],
        actions=[
            "결제 내역 확인",
            "저장 카드 확인",
            "로그인 기기 확인",
            "API 키·연동 앱 확인",
            "구독 상태 확인",
        ],
    ),
    "기기·보호자": CheckCategory(
        icon="📱",
        chips=["휴대폰", "PC", "태블릿", "보호자 연락"],
        actions=[
            "휴대폰 악성앱 검사",
            "PC 보안 점검",
            "의심 앱 삭제 전 증거 캡처",
            "보호자에게 상황 공유",
            "가까운 지원기관 확인",
        ],
    ),
}

INSTITUTIONS = [
    {
        "기관명": "경찰청 112 / 전기통신금융사기 통합신고",
        "거리": "전국 공식 신고",
        "연락처": "112 / 1566-1188",
        "지원 내용": "보이스피싱·스미싱 피해 신고, 악성앱 차단·피해구제 연계",
    },
    {
        "기관명": "KISA 118 상담센터",
        "거리": "전국 공식 상담",
        "연락처": "118",
        "지원 내용": "해킹·바이러스, 개인정보, 불법스팸, ICT 분쟁 상담",
    },
    {
        "기관명": "금융감독원 금융상담",
        "거리": "전국 공식 상담",
        "연락처": "1332",
        "지원 내용": "지급정지·금융사기 피해 상담 및 금융회사 연결",
    },
    {
        "기관명": "120 경기도콜센터",
        "거리": "경기도 민원·기관 안내",
        "연락처": "120 / 031-120",
        "지원 내용": "경기도 복지기관·부서·민원 상담 경로 안내",
    },
    {
        "기관명": "SK청솔노인복지관",
        "거리": "수원시 장안구 예시",
        "연락처": "031-257-6811",
        "지원 내용": "노인복지관 전화·내방 상담, 지역 대면 지원 연결",
    },
    {
        "기관명": "수원화성 노인복지관",
        "거리": "수원시 장안구 예시",
        "연락처": "031-290-3600",
        "지원 내용": "노인복지관 전화·내방 상담, 복지서비스 이용 안내",
    },
]


# -----------------------------
# CSS
# -----------------------------
st.markdown(
    """
<style>
:root {
    --navy: #0b1f3a;
    --blue: #1f6feb;
    --blue2: #0b4aa2;
    --teal: #0f9aa7;
    --red: #e74c3c;
    --orange: #f59e0b;
    --green: #10b981;
    --soft-blue: #eaf3ff;
    --soft-green: #e9f9f0;
    --soft-red: #fdeceb;
    --soft-yellow: #fff7e6;
    --gray-50: #f8fafc;
    --gray-100: #f1f5f9;
    --gray-200: #e2e8f0;
    --gray-700: #334155;
}

.main .block-container {
    max-width: 1180px;
    padding-top: 2.0rem;
    padding-bottom: 3.0rem;
}

h1, h2, h3 {
    color: var(--navy);
    letter-spacing: -0.05em;
}

.hero {
    padding: 1.2rem 1.35rem;
    border-radius: 20px;
    background: linear-gradient(135deg, #f8fbff 0%, #eef6ff 100%);
    border: 1px solid #d6e6fa;
    margin-bottom: 1.1rem;
}

.hero-title {
    font-size: 2.45rem;
    font-weight: 900;
    color: var(--navy);
    margin-bottom: .25rem;
}

.hero-subtitle {
    font-size: 1.1rem;
    font-weight: 750;
    color: #1e293b;
}

.hero-caption {
    margin-top: .45rem;
    color: #64748b;
    font-size: .92rem;
}

.step-badge {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-width: 2.15rem;
    height: 2.15rem;
    padding: 0 .65rem;
    border-radius: 999px;
    background: var(--blue2);
    color: #fff;
    font-weight: 900;
    margin-right: .55rem;
    font-size: 1rem;
}

.info-box, .warn-box, .success-box {
    padding: .95rem 1rem;
    border-radius: 12px;
    font-weight: 750;
    margin: .65rem 0 1rem;
}

.info-box {
    background: var(--soft-blue);
    color: #075985;
    border: 1px solid #cfe5ff;
}

.warn-box {
    background: var(--soft-red);
    color: #b42318;
    border: 1px solid #ffd7d2;
}

.success-box {
    background: var(--soft-green);
    color: #047857;
    border: 1px solid #c7f0d8;
}

.card {
    padding: 1rem 1.05rem;
    border: 1px solid var(--gray-200);
    background: #fff;
    border-radius: 16px;
    box-shadow: 0 8px 24px rgba(15, 23, 42, .06);
    margin-bottom: .85rem;
}

.mini-title {
    color: var(--navy);
    font-weight: 900;
    font-size: 1.05rem;
    margin-bottom: .45rem;
}

.muted {
    color: #64748b;
    font-size: .9rem;
}

.priority-1 {
    border-left: 8px solid #ef4444;
    background: #fff7f7;
}

.priority-2 {
    border-left: 8px solid #f59e0b;
    background: #fffaf0;
}

.priority-3 {
    border-left: 8px solid #0ea5e9;
    background: #f0f9ff;
}

.pill {
    display: inline-block;
    padding: .28rem .58rem;
    border-radius: 999px;
    background: #eef6ff;
    color: #1e3a8a;
    font-weight: 750;
    margin: .15rem .12rem;
    border: 1px solid #d7e7ff;
    font-size: .86rem;
}

.footer-note {
    color: #64748b;
    font-size: .83rem;
    margin-top: .5rem;
}

div[data-testid="stCheckbox"] label p {
    font-size: 1.0rem;
    color: #0f172a;
    line-height: 1.35;
}

.stButton > button {
    border-radius: 10px;
    font-weight: 800;
    border: 1px solid #cbd5e1;
}

textarea {
    border-radius: 10px !important;
}

.status-row {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: .8rem;
}

.status-card {
    background: white;
    border: 1px solid #dbeafe;
    border-radius: 14px;
    padding: .9rem;
    box-shadow: 0 6px 18px rgba(15,23,42,.05);
}
</style>
""",
    unsafe_allow_html=True,
)


# -----------------------------
# Safety helpers
# -----------------------------
def init_state() -> None:
    defaults = {
        "incident_text": EXAMPLE_INPUTS[0],
        "analysis_done": False,
        "incident_types": [],
        "priority_items": [],
        "sent_method": None,
        "check_values": {},
        "selected_categories": {category: True for category in CATEGORY_GUIDE},
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def safe_str(value: object, fallback: str = "") -> str:
    try:
        text = str(value).strip()
        return text if text else fallback
    except Exception:
        return fallback


def detect_incident_types(text: str) -> List[str]:
    normalized = safe_str(text)
    detected: List[str] = []

    for incident_type, keywords in INCIDENT_KEYWORDS.items():
        if any(keyword in normalized for keyword in keywords):
            detected.append(incident_type)

    if not detected:
        detected = ["부정결제", "계정탈취"]

    return [incident for incident in INCIDENT_ORDER if incident in detected]


def build_priority_items(
    incident_types: List[str],
    selected_categories: Dict[str, bool],
) -> List[Tuple[str, str, List[str], str]]:
    items: List[Tuple[str, str, List[str], str]] = []

    if "부정결제" in incident_types or selected_categories.get("금융·결제", False):
        items.append(
            (
                "1순위: 금전 피해 차단",
                "결제·카드·간편결제 확인",
                CATEGORY_GUIDE["금융·결제"].actions[:4],
                "priority-1",
            )
        )

    if (
        "계정탈취" in incident_types
        or "지인 확산" in incident_types
        or selected_categories.get("이메일·로그인 허브", False)
        or selected_categories.get("SNS·메신저", False)
    ):
        items.append(
            (
                "2순위: 계정 회수와 추가 확산 방지",
                "주 이메일·SNS·메신저부터 정리",
                CATEGORY_GUIDE["이메일·로그인 허브"].actions[:3]
                + CATEGORY_GUIDE["SNS·메신저"].actions[:2],
                "priority-2",
            )
        )

    if "악성앱 의심" in incident_types or selected_categories.get("기기·보호자", False):
        items.append(
            (
                "3순위: 기기 점검과 보호자 공유",
                "휴대폰·PC 점검 및 도움 요청",
                CATEGORY_GUIDE["기기·보호자"].actions[:5],
                "priority-3",
            )
        )

    if not items:
        items.append(
            (
                "확인 필요: 디지털 생활자산 점검",
                "선택된 카테고리를 기준으로 점검",
                ["주요 계정 비밀번호 변경", "최근 결제 내역 확인", "보호자에게 상황 공유"],
                "priority-3",
            )
        )

    return items


def make_guardian_message(
    incident_types: List[str],
    priority_items: List[Tuple[str, str, List[str], str]],
) -> str:
    incident = " / ".join(incident_types) if incident_types else "디지털 사고 의심"
    incomplete_actions: List[str] = []
    for _, _, actions, _ in priority_items[:2]:
        incomplete_actions.extend(actions[:2])

    if not incomplete_actions:
        incomplete_actions = ["카드·계정·기기 상태 확인 필요"]

    action_lines = "\n".join([f"- {action}" for action in incomplete_actions[:4]])

    return f"""[정신줄 케어 알림]
부모님 계정에 {incident} 사고가 의심되어 긴급 조치 중입니다.

현재 상태: 긴급 확인 필요
미완료 조치:
{action_lines}

가능하면 즉시 연락해 주세요.
"""


def section_header(number: int, title: str) -> None:
    st.markdown(f"## <span class='step-badge'>{number}</span>{title}", unsafe_allow_html=True)


# -----------------------------
# Render functions
# -----------------------------
def render_header() -> None:
    st.markdown(
        """
        <div class="hero">
            <div class="hero-title">🚨 정신줄 케어</div>
            <div class="hero-subtitle">AI 기반 디지털 사고 대응·복구 지원 플랫폼</div>
            <div class="hero-caption">
                사고를 직접 차단하지 않고, 공식 절차를 놓치지 않도록 복구 순서를 안내합니다.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar() -> None:
    with st.sidebar:
        st.header("시연 설정")
        st.caption("실제 계정번호·카드번호·비밀번호는 입력하지 않습니다.")
        st.divider()

        st.subheader("복구 체크카드")
        for category in CATEGORY_GUIDE:
            st.session_state.selected_categories[category] = st.checkbox(
                category,
                value=bool(st.session_state.selected_categories.get(category, True)),
                key=f"cat_{category}",
            )

        st.divider()
        if st.button("시연 상태 초기화"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()


def render_input() -> None:
    section_header(1, "무슨 일이 일어났나요?")
    st.caption("피해 상황을 편하게 말씀해 주세요. 실제 카드번호·계정 비밀번호는 입력하지 마세요.")

    col_a, col_b = st.columns([1.25, 1])
    with col_a:
        example = st.selectbox("입력 예시", EXAMPLE_INPUTS, index=0)
    with col_b:
        st.markdown(
            "<div class='info-box'>💡 해외결제·계정탈취·지인 확산·악성앱 의심 상황을 입력하면 우선순위를 정리합니다.</div>",
            unsafe_allow_html=True,
        )

    if not safe_str(st.session_state.get("incident_text")):
        st.session_state.incident_text = example

    st.session_state.incident_text = st.text_area(
        "상황 설명",
        value=st.session_state.incident_text,
        height=115,
        placeholder="예: 해외에서 제 카드 결제 이력이 문자로 날아왔어요",
        label_visibility="collapsed",
    )

    if st.button("AI 긴급 복구 안내 시작", type="primary"):
        if not safe_str(st.session_state.incident_text):
            st.warning("상황을 한 줄 이상 입력해 주세요.")
            return

        try:
            incident_types = detect_incident_types(st.session_state.incident_text)
            priority_items = build_priority_items(incident_types, st.session_state.selected_categories)

            st.session_state.incident_types = incident_types
            st.session_state.priority_items = priority_items
            st.session_state.analysis_done = True
            st.session_state.check_values = {}
            st.toast("AI 긴급 복구 안내가 생성되었습니다.", icon="✅")
        except Exception:
            st.session_state.analysis_done = False
            st.warning("분석을 완료하지 못했습니다. 입력 문장을 조금 더 짧게 바꿔 다시 시도해 주세요.")


def render_analysis() -> None:
    if not st.session_state.analysis_done:
        return

    section_header(2, "AI 사고 분석 결과")
    incident_text = " / ".join(st.session_state.incident_types)

    st.markdown(
        f"<div class='warn-box'>⚠️ [위험] {incident_text} 유형으로 예비분류되었습니다.</div>",
        unsafe_allow_html=True,
    )

    section_header(3, "지금 바로 해야 할 일 (우선순위)")
    total = 0
    completed = 0

    for p_idx, (title, subtitle, actions, css_class) in enumerate(st.session_state.priority_items, start=1):
        st.markdown(
            f"""
            <div class="card {css_class}">
                <div class="mini-title">{title}</div>
                <div class="muted">{subtitle}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        for a_idx, action in enumerate(actions, start=1):
            total += 1
            key = f"todo_{p_idx}_{a_idx}"
            checked = st.checkbox(action, key=key)
            st.session_state.check_values[key] = checked
            completed += int(bool(checked))

    if total:
        st.progress(completed / total, text=f"체크리스트 진행률: {completed}/{total}")

    st.caption("※ 본 서비스는 공식 절차를 안내하는 보조 서비스이며, 금융거래·계정 제어를 직접 수행하지 않습니다.")


def render_check_card() -> None:
    section_header(4, "디지털 생활자산 복구 체크카드")
    st.markdown(
        "<div class='info-box'>🔒 실제 계정번호·카드번호·비밀번호는 저장하지 않고, 사용 중인 서비스 카테고리만 확인합니다.</div>",
        unsafe_allow_html=True,
    )

    cols = st.columns(3)
    for idx, (category, guide) in enumerate(CATEGORY_GUIDE.items()):
        selected = st.session_state.selected_categories.get(category, True)
        opacity = "1" if selected else ".42"

        with cols[idx % 3]:
            chips = "".join([f"<span class='pill'>{chip}</span>" for chip in guide.chips])
            action_preview = " / ".join(guide.actions[:3])
            st.markdown(
                f"""
                <div class="card" style="opacity:{opacity};">
                    <div class="mini-title">{guide.icon} {category}</div>
                    <div>{chips}</div>
                    <div class="footer-note">{action_preview}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_guardian() -> None:
    if not st.session_state.analysis_done:
        return

    section_header(5, "가족·보호자에게 알림 전송 (기술 시연)")
    st.markdown(
        "<div class='info-box'>💡 실제 상용화 시 사용자 동의 기반으로 보호자에게 현재 상황과 미완료 조치를 공유합니다.</div>",
        unsafe_allow_html=True,
    )

    message = make_guardian_message(st.session_state.incident_types, st.session_state.priority_items)
    st.text_area("보호자 알림 문구", value=message, height=155, label_visibility="collapsed")

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("📋 1. 문구 복사하기", use_container_width=True):
            st.session_state.sent_method = "copy"
    with col2:
        if st.button("💬 2. 메신저 전송", use_container_width=True):
            st.session_state.sent_method = "messenger"
    with col3:
        if st.button("🔔 3. 실시간 앱 알림", use_container_width=True):
            st.session_state.sent_method = "push"

    if st.session_state.sent_method == "copy":
        st.success("텍스트가 클립보드에 복사된 것으로 가정한 시연입니다. 실제 구현 시 브라우저 권한과 연동합니다.")
    elif st.session_state.sent_method == "messenger":
        st.success("보호자 메신저로 안전 공유 카드가 전송된 것으로 가정한 시연입니다.")
    elif st.session_state.sent_method == "push":
        st.success("보호자 기기로 실시간 경고 알림이 발송된 것으로 가정한 시연입니다.")


def render_institutions() -> None:
    if not st.session_state.analysis_done:
        return

    section_header(6, "혼자 하기 어려우시다면? 공식 신고·상담 경로와 가까운 지원기관")
    st.markdown(
        "<div class='success-box'>📍 공식 신고·상담 경로와 경기도 공공데이터 기반 지역 지원기관을 함께 안내합니다.</div>",
        unsafe_allow_html=True,
    )

    cols = st.columns(2)
    for idx, institution in enumerate(INSTITUTIONS):
        with cols[idx % 2]:
            st.markdown(
                f"""
                <div class="card">
                    <div class="mini-title">🏢 {institution["기관명"]}</div>
                    <div><b>거리</b> · {institution["거리"]}</div>
                    <div><b>연락처</b> · {institution["연락처"]}</div>
                    <div><b>지원 내용</b> · {institution["지원 내용"]}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.caption("※ 112·118·1332·120은 공식 신고·상담 경로이며, 노인복지관 항목은 수원시 예시입니다. 실제 적용 시 현재 위치 기반 경기도 공공데이터 API로 가까운 기관을 재정렬합니다.")


def render_status() -> None:
    st.divider()
    done = sum(int(bool(v)) for v in st.session_state.check_values.values())
    total = len(st.session_state.check_values)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("사고 유형", len(st.session_state.incident_types) if st.session_state.analysis_done else 0)
    c2.metric("완료 조치", f"{done}/{total}" if total else "0/0")
    c3.metric("보호자 공유", "준비" if st.session_state.analysis_done else "대기")
    c4.metric("기관 안내", "가능" if st.session_state.analysis_done else "대기")


def main() -> None:
    init_state()
    render_sidebar()
    render_header()
    render_input()

    if st.session_state.analysis_done:
        st.divider()
        render_analysis()
        st.divider()
        render_check_card()
        st.divider()
        render_guardian()
        st.divider()
        render_institutions()
        render_status()
    else:
        st.markdown(
            """
            <div class="card">
                <div class="mini-title">시연 흐름</div>
                사고 입력 → AI 사고 분석 → 우선순위 체크리스트 → 가족·보호자 공유 → 가까운 지원기관 안내
            </div>
            """,
            unsafe_allow_html=True,
        )


if __name__ == "__main__":
    main()
