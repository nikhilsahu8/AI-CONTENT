import streamlit as st
import re

from config         import get_model
from prompt_builder import generate_post

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title  = "LinkedIn Post Generator",
    page_icon   = "✦",
    layout      = "centered",
    initial_sidebar_state = "collapsed",
)

# ─────────────────────────────────────────────
#  PREMIUM BLACK THEME
# ─────────────────────────────────────────────
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400&family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400&display=swap" rel="stylesheet">

<style>
:root {
    --black:   #0a0a0a;
    --surface: #111111;
    --card:    #181818;
    --border:  #2a2a2a;
    --gold:    #c9a84c;
    --gold-lt: #e8c97a;
    --white:   #f0ede6;
    --muted:   #7a7772;
    --danger:  #c0392b;
    --success: #27ae60;
    --font-display: 'Cormorant Garamond', Georgia, serif;
    --font-ui:      'Syne', sans-serif;
    --font-mono:    'DM Mono', monospace;
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--black) !important;
    color: var(--white) !important;
}
[data-testid="stHeader"], [data-testid="stToolbar"],
[data-testid="stDecoration"], footer { display: none !important; }

::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: var(--black); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }

[data-testid="stMainBlockContainer"] {
    padding: 3rem 2rem !important;
    max-width: 780px;
    margin: 0 auto;
}

.hero-title {
    font-family: var(--font-display);
    font-size: clamp(2.8rem, 6vw, 4.5rem);
    font-weight: 300;
    color: var(--white);
    letter-spacing: -0.02em;
    line-height: 1.1;
    margin: 0 0 0.25rem;
}
.hero-title span { color: var(--gold); font-style: italic; }
.hero-sub {
    font-family: var(--font-ui);
    font-size: 0.72rem;
    letter-spacing: 0.28em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 3rem;
}

.section-label {
    font-family: var(--font-ui);
    font-size: 0.65rem;
    font-weight: 600;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: var(--gold);
    margin: 2.4rem 0 0.9rem;
    display: flex;
    align-items: center;
    gap: 10px;
}
.section-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(to right, var(--border), transparent);
}

[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 4px !important;
    color: var(--white) !important;
    font-family: var(--font-ui) !important;
    font-size: 0.92rem !important;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stTextArea"] textarea:focus {
    border-color: var(--gold) !important;
    box-shadow: 0 0 0 3px rgba(201,168,76,0.08) !important;
}
[data-testid="stTextInput"] label,
[data-testid="stTextArea"] label,
[data-testid="stSelectbox"] label {
    font-family: var(--font-ui) !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.12em !important;
    font-weight: 600 !important;
    color: var(--muted) !important;
    text-transform: uppercase !important;
}

[data-baseweb="popover"] ul {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
}
[data-baseweb="menu"] li:hover { background: var(--surface) !important; }
[data-baseweb="menu"] li { color: var(--white) !important; }

[data-testid="stButton"] button {
    background: var(--gold) !important;
    color: #0a0a0a !important;
    font-family: var(--font-ui) !important;
    font-size: 0.75rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.2em !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 3px !important;
    padding: 0.75rem 2.5rem !important;
    width: 100% !important;
    margin-top: 1.5rem !important;
    transition: all 0.2s !important;
}
[data-testid="stButton"] button:hover {
    background: var(--gold-lt) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 30px rgba(201,168,76,0.2) !important;
}

.output-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-top: 2px solid var(--gold);
    border-radius: 4px;
    padding: 2rem;
    margin: 2rem 0;
    position: relative;
}
.output-card::before {
    content: '✦';
    position: absolute;
    top: -0.7rem;
    left: 2rem;
    background: var(--card);
    padding: 0 0.5rem;
    color: var(--gold);
    font-size: 0.85rem;
}
.output-text {
    font-family: var(--font-ui);
    font-size: 0.95rem;
    line-height: 1.8;
    color: var(--white);
    white-space: pre-wrap;
}
.copy-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 1.5rem;
    padding-top: 1.2rem;
    border-top: 1px solid var(--border);
}
.post-meta { font-family: var(--font-mono); font-size: 0.72rem; color: var(--muted); }

.badge { display: inline-block; font-family: var(--font-ui); font-size: 0.65rem;
         font-weight: 600; letter-spacing: 0.18em; text-transform: uppercase;
         padding: 0.3rem 0.85rem; border-radius: 2px; }
.badge-success { background: rgba(39,174,96,0.12); color: var(--success); border: 1px solid rgba(39,174,96,0.25); }
.badge-error   { background: rgba(192,57,43,0.12);  color: var(--danger);  border: 1px solid rgba(192,57,43,0.25); }

.luxury-divider {
    text-align: center; margin: 2.5rem 0;
    color: var(--muted); font-family: var(--font-display);
    font-size: 1.2rem; letter-spacing: 0.5em;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  SESSION STATE
# ─────────────────────────────────────────────
for key, default in {
    "generated_post": "",
    "saved_filename": "",
    "word_count": 0,
}.items():
    if key not in st.session_state:
        st.session_state[key] = default

# ─────────────────────────────────────────────
#  HERO
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero-title">LinkedIn Post<br><span>Generator</span></div>
<div class="hero-sub">AI · Powered · by Anthropic Claude</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  SECTION 1 — CONTENT
# ─────────────────────────────────────────────
st.markdown('<div class="section-label">01 &nbsp; Content</div>', unsafe_allow_html=True)

topic = st.text_input(
    "Post Topic",
    placeholder="e.g.  Why I quit my ₹40L/year job to start up …",
)

col1, col2 = st.columns(2)
with col1:
    # ✅ Exact VALID_TONES from user_inputs.py
    tone = st.selectbox("Tone", [
        "Professional",
        "Inspirational",
        "Humorous",
        "Funny",
        "Angry",
        "Sad",
    ])
with col2:
    audience = st.text_input("Target Audience", placeholder="e.g.  Founders, HR, Students …")

# ─────────────────────────────────────────────
#  SECTION 2 — POST STYLE
# ─────────────────────────────────────────────
st.markdown('<div class="section-label">02 &nbsp; Post Style</div>', unsafe_allow_html=True)

col3, col4 = st.columns(2)
with col3:
    # ✅ Exact VALID_LENGTHS from user_inputs.py
    length = st.selectbox("Post Length", [
        "Short (100–150 words)",
        "Medium (200–300 words)",
        "Long (400–500 words)",
    ], index=1)
with col4:
    # ✅ Exact VALID_FRAMEWORKS from user_inputs.py
    framework = st.selectbox("Framework", [
        "AIDA (Attention, Interest, Desire, Action)",
        "PAS (Problem, Agitate, Solution)",
        "Storytelling",
        "Listicle",
        "How-to / Tips",
        "None",
    ])

# ─────────────────────────────────────────────
#  GENERATE
# ─────────────────────────────────────────────
st.markdown('<div class="luxury-divider">· · ·</div>', unsafe_allow_html=True)

if st.button("✦  Generate LinkedIn Post"):

    if not topic.strip():
        st.markdown('<span class="badge badge-error">Topic Required</span>', unsafe_allow_html=True)
        st.stop()

    if not audience.strip():
        st.markdown('<span class="badge badge-error">Audience Required</span>', unsafe_allow_html=True)
        st.stop()

    # ✅ Keys exactly match user_inputs.py ka inputs dict
    inputs = {
        "topic":     topic.strip(),
        "tone":      tone,
        "audience":  audience.strip(),
        "length":    length,
        "framework": framework,
    }

    with st.spinner("Crafting your post…"):
        try:
            model = get_model()
            post  = generate_post(model, inputs)

            st.session_state.generated_post = post
            st.session_state.word_count     = len(post.split())

            safe_name = re.sub(r'[^a-zA-Z0-9_]', '_', topic.strip())
            filename  = f"LINKEDIN_POST_{safe_name}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(post)
            st.session_state.saved_filename = filename

        except Exception as e:
            st.markdown(f'<span class="badge badge-error">Error: {e}</span>', unsafe_allow_html=True)
            st.stop()

# ─────────────────────────────────────────────
#  OUTPUT
# ─────────────────────────────────────────────
if st.session_state.generated_post:
    st.markdown('<div class="section-label">03 &nbsp; Generated Post</div>', unsafe_allow_html=True)

    post_html = (st.session_state.generated_post
                 .replace("&", "&amp;")
                 .replace("<", "&lt;")
                 .replace(">", "&gt;"))

    st.markdown(f"""
    <div class="output-card">
        <div class="output-text">{post_html}</div>
        <div class="copy-row">
            <span class="post-meta">{st.session_state.word_count} words</span>
            <span class="badge badge-success">Generated ✓</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.download_button(
        label    = "↓  Download .txt",
        data     = st.session_state.generated_post,
        file_name= st.session_state.saved_filename or "linkedin_post.txt",
        mime     = "text/plain",
        use_container_width=True,
    )

# ─────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────
st.markdown("""
<div style="margin-top:5rem; text-align:center;
            font-family:'Syne',sans-serif; font-size:0.65rem;
            letter-spacing:0.2em; text-transform:uppercase; color:#3a3a3a;">
    Powered by Claude &nbsp;·&nbsp; Anthropic
</div>
""", unsafe_allow_html=True)
