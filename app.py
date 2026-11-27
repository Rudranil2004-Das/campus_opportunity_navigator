
import streamlit as st
import html

from assistant import ask_navigator, get_saved_drafts
from data import OPPORTUNITIES


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Campus Navigator | Career Intelligence",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==========================================================
# 2. CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --primary: #635BFF;
    --primary-light: #EFEEFF;
    --dark: #111827;
    --muted: #8490A3;
    --border: #E9ECF2;
    --background: #F6F7FB;
    --white: #FFFFFF;
    --green: #16A078;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: var(--background);
    color: var(--dark);
}

.block-container {
    max-width: 1450px;
    padding: 2rem 3rem 4rem;
}

#MainMenu, footer {
    visibility: hidden;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #252E40;
}

[data-testid="stSidebar"] * {
    color: #E5E7EB;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: white;
}

[data-testid="stSidebar"] input,
[data-testid="stSidebar"] textarea {
    background: #202A3B;
    color: white;
    border: 1px solid #344155;
    border-radius: 9px;
}

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #202A3B;
    border-color: #344155;
    color: white;
}

[data-testid="stSidebar"] hr {
    border-color: #344155;
}

.sidebar-brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 23px;
    font-weight: 700;
    color: white;
    margin: 5px 0 4px;
}

.sidebar-brand span {
    color: #8B83FF;
}

.sidebar-caption {
    font-size: 11px;
    color: #8995AA;
    letter-spacing: 1.5px;
    margin-bottom: 28px;
}

.sidebar-label {
    color: #8995AA;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin: 20px 0 12px;
}

.sidebar-tip {
    background: #202A3B;
    border: 1px solid #344155;
    padding: 14px;
    border-radius: 12px;
    color: #C5CDDB;
    font-size: 12px;
    line-height: 1.8;
    margin-top: 8px;
}

/* HEADER */

.topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 28px;
}

.topbar-label {
    color: #8791A3;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.7px;
}

.topbar-right {
    background: white;
    border: 1px solid var(--border);
    padding: 9px 15px;
    border-radius: 30px;
    color: #626E81;
    font-size: 11px;
    font-weight: 700;
}

/* HERO */

.hero {
    background: linear-gradient(120deg, #171F3C, #29235E 70%, #5144B8);
    border-radius: 22px;
    padding: 38px 40px;
    min-height: 245px;
    position: relative;
    overflow: hidden;
    margin-bottom: 28px;
}

.hero:after {
    content: "✳";
    position: absolute;
    right: 55px;
    top: -95px;
    font-size: 330px;
    color: rgba(255,255,255,0.055);
}

.hero-tag {
    display: inline-block;
    color: #D6D2FF;
    background: rgba(255,255,255,0.10);
    border: 1px solid rgba(255,255,255,0.16);
    padding: 7px 12px;
    border-radius: 30px;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.4px;
}

.hero h1 {
    color: white !important;
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(30px, 4vw, 43px) !important;
    line-height: 1.2;
    margin: 17px 0 9px;
    font-weight: 700 !important;
}

.hero h1 span {
    color: #A9A2FF;
}

.hero p {
    color: #C5C9DF;
    font-size: 13px;
    line-height: 1.8;
    max-width: 570px;
    margin-bottom: 0;
}

/* SECTION TITLES */

.section-label {
    font-size: 10px;
    font-weight: 800;
    color: #929CAF;
    letter-spacing: 1.7px;
    margin-bottom: 7px;
}

.section-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 25px;
    font-weight: 700;
    color: #172033;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #8A95A7;
    font-size: 12px;
    line-height: 1.7;
    margin-bottom: 20px;
}

/* METRICS */

.metric-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 20px;
    min-height: 120px;
}

.metric-icon {
    font-size: 20px;
    margin-bottom: 10px;
}

.metric-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 27px;
    font-weight: 700;
    color: #172033;
}

.metric-label {
    color: #8792A4;
    font-size: 11px;
    margin-top: 3px;
}

/* OPPORTUNITY CARDS */

.op-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 12px;
    transition: 0.2s;
}

.op-card:hover {
    border-color: #B7B1FF;
}

.op-company {
    font-size: 10px;
    color: #8D96A7;
    font-weight: 800;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 7px;
}

.op-role {
    font-family: 'Space Grotesk', sans-serif;
    color: #182135;
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 10px;
}

.op-chip {
    display: inline-block;
    background: #F0EFFF;
    color: #635BFF;
    padding: 5px 9px;
    border-radius: 6px;
    font-size: 10px;
    font-weight: 700;
    margin: 3px 4px 3px 0;
}

.op-info {
    color: #778397;
    font-size: 12px;
    line-height: 2;
    margin-top: 12px;
}

/* CHAT */

[data-testid="stChatMessage"] {
    background: white;
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 14px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    border: 1px solid #DCDFF0;
    border-radius: 14px;
    background: white;
}

[data-testid="stChatInput"]:focus-within {
    border-color: #8B83FF;
}

/* BUTTONS */

.stButton > button {
    background: var(--primary);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    min-height: 42px;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #5048DB;
    color: white;
    border: none;
}

.stButton > button:focus {
    color: white;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea {
    border: 1px solid #E4E7EF;
    border-radius: 10px;
    background: white;
}

/* TABS */

.stTabs [data-baseweb="tab-list"] {
    gap: 22px;
    border-bottom: 1px solid var(--border);
}

.stTabs [data-baseweb="tab"] {
    color: #7B8699;
    font-weight: 700;
    font-size: 13px;
}

.stTabs [aria-selected="true"] {
    color: #635BFF !important;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background: white;
    border: 1px solid var(--border);
    border-radius: 12px;
}

/* EMPTY STATES */

.empty-state {
    background: white;
    border: 1px dashed #D8DCE7;
    padding: 35px;
    border-radius: 16px;
    text-align: center;
    color: #8792A4;
    font-size: 13px;
}

/* FOOTER */

.footer {
    text-align: center;
    border-top: 1px solid var(--border);
    padding-top: 22px;
    margin-top: 55px;
    color: #9AA3B2;
    font-size: 11px;
}

/* MOBILE */

@media(max-width: 700px) {
    .block-container {
        padding: 1rem;
    }

    .hero {
        padding: 25px;
    }

    .hero:after {
        right: -100px;
    }

    .topbar-right {
        display: none;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 3. HTML HELPER
# ==========================================================

def render_html(content):
    content = "\n".join(
        line.lstrip() for line in content.splitlines()
    )
    st.markdown(content, unsafe_allow_html=True)


# ==========================================================
# 4. SIDEBAR - STUDENT PROFILE
# ==========================================================

with st.sidebar:

    render_html("""
    <div class="sidebar-brand">
        🎓 CAMPUS<span>LY</span>
    </div>

    <div class="sidebar-caption">
        CAREER INTELLIGENCE PLATFORM
    </div>

    <div class="sidebar-label">
        YOUR STUDENT PROFILE
    </div>
    """)

    student_name = st.text_input(
        "Full name",
        placeholder="Enter your name"
    )

    student_email = st.text_input(
        "Email address",
        placeholder="you@example.com"
    )

    student_year = st.selectbox(
        "Academic year",
        [1, 2, 3, 4],
        index=2,
        format_func=lambda x: f"Year {x}"
    )

    student_skills = st.text_area(
        "Your skills",
        "python, sql, pandas, prompt engineering",
        height=100
    )

    preferred_location = st.selectbox(
        "Preferred location",
        ["Any", "Kolkata", "India"]
    )

    st.divider()

    render_html("""
    <div class="sidebar-label">
        QUICK PROMPTS
    </div>

    <div class="sidebar-tip">
        💡 Find internships for Python and SQL.
        <br><br>
        🎯 Check eligibility for INT102.
        <br><br>
        💰 Estimate stipend for INT103.
        <br><br>
        📝 Save an application draft for INT101.
    </div>
    """)

    st.write("")

    if st.button(
        "Clear conversation",
        use_container_width=True
    ):
        st.session_state.chat = []
        st.rerun()


# ==========================================================
# 5. TOP HEADER
# ==========================================================

render_html("""
<div class="topbar">

    <div>
        <div class="topbar-label">
            CAMPUS / CAREER DASHBOARD
        </div>
    </div>

    <div class="topbar-right">
        ✦ AI-POWERED PLACEMENT ASSISTANT
    </div>

</div>
""")


# ==========================================================
# 6. HERO SECTION
# ==========================================================

render_html("""
<div class="hero">

    <div class="hero-tag">
        ✦ YOUR CAREER JOURNEY STARTS HERE
    </div>

    <h1>
        Find your next<br>
        <span>big opportunity.</span>
    </h1>

    <p>
        Explore internships, discover opportunities that match
        your skills, check eligibility and prepare better
        applications with your personal AI placement assistant.
    </p>

</div>
""")


# ==========================================================
# 7. DASHBOARD METRICS
# ==========================================================

total_opportunities = len(OPPORTUNITIES)

unique_companies = len({
    item.get("company", "")
    for item in OPPORTUNITIES
})

location_count = len({
    item.get("location", "")
    for item in OPPORTUNITIES
})

m1, m2, m3 = st.columns(3)

metrics = [
    (m1, "🎯", total_opportunities, "Available opportunities"),
    (m2, "🏢", unique_companies, "Hiring organisations"),
    (m3, "📍", location_count, "Locations covered"),
]

for col, icon, value, label in metrics:
    with col:
        render_html(f"""
        <div class="metric-card">
            <div class="metric-icon">{icon}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
        </div>
        """)


st.write("")


# ==========================================================
# 8. MAIN TABS
# ==========================================================

tab_chat, tab_catalogue, tab_drafts = st.tabs([
    "✦  AI Assistant",
    "⌕  Explore Opportunities",
    "▤  Saved Drafts"
])


# ==========================================================
# 9. AI ASSISTANT
# ==========================================================

if "chat" not in st.session_state:
    st.session_state.chat = []


with tab_chat:

    render_html("""
    <div class="section-label">
        YOUR PERSONAL CAREER GUIDE
    </div>

    <div class="section-title">
        Ask. Explore. Get hired.
    </div>

    <div class="section-subtitle">
        Ask questions about internships, eligibility,
        stipends and application preparation.
    </div>
    """)

    # Starter prompts

    if not st.session_state.chat:

        st.info(
            "👋 Welcome! I'm your AI placement assistant. "
            "Tell me what kind of opportunity you're looking for."
        )

        p1, p2 = st.columns(2)

        with p1:
            if st.button(
                "🔍 Find Python internships",
                use_container_width=True
            ):
                st.session_state.pending_question = (
                    "Find internships for Python and SQL."
                )
                st.rerun()

        with p2:
            if st.button(
                "🎯 Check my eligibility",
                use_container_width=True
            ):
                st.session_state.pending_question = (
                    "Check which opportunities I qualify for."
                )
                st.rerun()

    # Previous messages

    for item in st.session_state.chat:

        with st.chat_message(item["role"]):

            st.markdown(item["content"])

    # New question

    question = st.chat_input(
        "Ask about internships, eligibility, stipend or applications..."
    )

    if "pending_question" in st.session_state:
        question = st.session_state.pop("pending_question")

    if question:

        profile_context = (
            f"Student profile: "
            f"name={student_name or 'Not provided'}, "
            f"email={student_email or 'Not provided'}, "
            f"year={student_year}, "
            f"skills={student_skills}, "
            f"location={preferred_location}. "
            f"Student request: {question}"
        )

        st.session_state.chat.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner(
                "Finding the right opportunities..."
            ):

                try:
                    answer = ask_navigator(profile_context)
                    answer = str(answer)

                except Exception as error:
                    answer = (
                        "Something went wrong while processing "
                        f"your request: {error}"
                    )

            st.markdown(answer)

        st.session_state.chat.append({
            "role": "assistant",
            "content": answer
        })


# ==========================================================
# 10. OPPORTUNITY CATALOGUE
# ==========================================================

with tab_catalogue:

    render_html("""
    <div class="section-label">
        DISCOVER YOUR NEXT MOVE
    </div>

    <div class="section-title">
        Opportunity explorer.
    </div>

    <div class="section-subtitle">
        Browse available internships and explore their requirements.
    </div>
    """)

    search_col, location_col = st.columns([1.5, 1])

    with search_col:
        search = st.text_input(
            "Search opportunities",
            placeholder="Search by role, company, skill or ID..."
        )

    with location_col:
        location_filter = st.selectbox(
            "Filter by location",
            ["All locations", "Kolkata", "India", "Remote"]
        )

    filtered = []

    for item in OPPORTUNITIES:

        searchable = " ".join([
            str(item.get("id", "")),
            str(item.get("role", "")),
            str(item.get("company", "")),
            " ".join(item.get("skills", []))
        ]).lower()

        if search and search.lower() not in searchable:
            continue

        item_location = str(
            item.get("location", "")
        ).lower()

        if location_filter != "All locations":

            selected = location_filter.lower()

            if selected == "remote":
                if "remote" not in item_location:
                    continue

            elif selected not in item_location:
                continue

        filtered.append(item)

    st.caption(
        f"Showing {len(filtered)} of {total_opportunities} opportunities"
    )

    if filtered:

        for start in range(0, len(filtered), 2):

            cols = st.columns(2, gap="medium")

            for col, item in zip(
                cols,
                filtered[start:start + 2]
            ):

                with col:

                    role = html.escape(
                        str(item.get("role", "Internship"))
                    )

                    company = html.escape(
                        str(item.get("company", "Company"))
                    )

                    item_id = html.escape(
                        str(item.get("id", "N/A"))
                    )

                    skills = item.get("skills", [])

                    skill_html = "".join(
                        f'<span class="op-chip">{html.escape(str(skill))}</span>'
                        for skill in skills
                    )

                    stipend_min = item.get("stipend_min", 0)
                    stipend_max = item.get("stipend_max", 0)

                    render_html(f"""
                    <div class="op-card">

                        <div class="op-company">
                            {company} · {item_id}
                        </div>

                        <div class="op-role">
                            {role}
                        </div>

                        <div>
                            {skill_html}
                        </div>

                        <div class="op-info">
                            🎓 Minimum year:
                            {item.get("min_year", "N/A")}
                            <br>

                            ⏳ Duration:
                            {item.get("duration_months", "N/A")} months
                            <br>

                            💰 Monthly stipend:
                            ₹{stipend_min:,} – ₹{stipend_max:,}
                            <br>

                            📍 Location:
                            {html.escape(str(item.get("location", "N/A")))}
                            <br>

                            💻 Mode:
                            {html.escape(str(item.get("mode", "N/A")))}
                        </div>

                    </div>
                    """)

                    with st.expander(
                        f"View {item_id} details"
                    ):

                        st.write("**Company:**", item.get("company"))
                        st.write("**Role:**", item.get("role"))
                        st.write("**Skills:**", ", ".join(skills))
                        st.write("**Minimum academic year:**", item.get("min_year"))
                        st.write("**Duration:**", item.get("duration_months"), "months")
                        st.write("**Location:**", item.get("location"))
                        st.write("**Mode:**", item.get("mode"))

                        st.write(
                            "**Monthly stipend:**",
                            f"₹{stipend_min:,} - ₹{stipend_max:,}"
                        )

                        if st.button(
                            f"Ask AI about {item_id}",
                            key=f"ask_{item_id}"
                        ):

                            st.session_state.pending_question = (
                                f"Check whether I qualify for {item_id} "
                                f"and explain the opportunity."
                            )

                            st.rerun()

    else:

        st.info(
            "No opportunities match your search. "
            "Try a different keyword or location."
        )


# ==========================================================
# 11. SAVED DRAFTS
# ==========================================================

with tab_drafts:

    render_html("""
    <div class="section-label">
        YOUR APPLICATION WORKSPACE
    </div>

    <div class="section-title">
        Saved application drafts.
    </div>

    <div class="section-subtitle">
        Keep track of the application drafts prepared by your AI assistant.
    </div>
    """)

    st.warning(
        "⚠️ Drafts are saved locally for human review. "
        "They are NOT submitted applications."
    )

    refresh_col, info_col = st.columns([1, 3])

    with refresh_col:

        if st.button(
            "↻ Refresh drafts",
            use_container_width=True
        ):
            st.rerun()

    with info_col:
        st.caption(
            "Refresh the list to view the latest saved application drafts."
        )

    try:

        drafts = get_saved_drafts()

        if drafts:

            st.dataframe(
                drafts,
                use_container_width=True,
                hide_index=True
            )

        else:

            render_html("""
            <div class="empty-state">
                <div style="font-size:35px;margin-bottom:10px;">
                    📝
                </div>

                <strong>No saved drafts yet.</strong>

                <br><br>

                Ask the AI assistant to prepare an application draft
                for an opportunity. Your saved drafts will appear here.
            </div>
            """)

    except Exception as error:

        st.error(
            f"Unable to retrieve saved drafts: {error}"
        )


# ==========================================================
# 12. FOOTER
# ==========================================================

render_html("""
<div class="footer">

    <div style="
        color:#635BFF;
        font-family:'Space Grotesk',sans-serif;
        font-size:18px;
        font-weight:700;
        margin-bottom:7px;
    ">
        🎓 CAMPUSLY
    </div>

    Your skills. Your opportunities. Your future.

    <br><br>

    Built with Python · Streamlit · Gemini AI

</div>
""")
