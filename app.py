import os
import streamlit as st
from google import genai


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="SUNDATANG.AI",
    page_icon="♪",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CSS
# ============================================================

st.markdown("""
<style>

/* =========================
   MAIN PAGE
   ========================= */

.stApp {
    background: #0B0F0D;
    color: #E8E1D4;
}

.block-container {
    max-width: 1180px;
    padding-top: 1rem;
    padding-bottom: 4rem;
}

header[data-testid="stHeader"] {
    background: transparent !important;
}


/* =========================
   SIDEBAR
   ========================= */

[data-testid="stSidebar"] {
    background: #111713;
    border-right: 1px solid #29352E;
}

.sidebar-title {
    color: #E9E1D3;
    font-size: 22px;
    font-weight: 800;
}

.sidebar-subtitle {
    color: #737D77;
    font-size: 10px;
    letter-spacing: 2px;
    margin-top: 2px;
}

.sidebar-section {
    color: #B89A68;
    font-size: 9px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-top: 28px;
    margin-bottom: 10px;
}

.sidebar-card {
    background: #18201B;
    border: 1px solid #2B3830;
    border-radius: 12px;
    padding: 12px;
    margin-bottom: 8px;
}

.sidebar-card-title {
    color: #E5DED1;
    font-size: 13px;
    font-weight: 700;
}

.sidebar-card-text {
    color: #7B867F;
    font-size: 11px;
    line-height: 1.5;
    margin-top: 3px;
}

.sidebar-status {
    color: #7CBF87;
    font-size: 10px;
    margin-top: 12px;
}


/* =========================
   BRAND
   ========================= */

.brand-row {
    display: flex;
    align-items: center;
    gap: 11px;
    margin-bottom: 22px;
}

.brand-icon {
    width: 40px;
    height: 40px;
    border-radius: 11px;
    background: #B89A68;
    color: #111;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 21px;
    font-weight: 900;
}

.brand-name {
    color: #EEE7DB;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: -1px;
}

.brand-subtitle {
    color: #6E7972;
    font-size: 9px;
    letter-spacing: 2px;
    margin-top: -4px;
}


/* =========================
   HERO
   ========================= */

.hero-box {
    background: linear-gradient(
        135deg,
        #1C3024,
        #111813
    );

    border: 1px solid #33443A;
    border-radius: 20px;
    padding: 30px;
    min-height: 230px;
}

.hero-eyebrow {
    color: #C4A36D;
    font-size: 9px;
    font-weight: 850;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

.hero-title {
    color: #F0E9DC;
    font-size: 34px;
    font-weight: 800;
    line-height: 1.08;
    letter-spacing: -1.4px;
    margin-bottom: 15px;
}

.hero-description {
    color: #9AA59D;
    font-size: 13px;
    line-height: 1.7;
}


/* =========================
   IMAGE
   ========================= */

[data-testid="stImage"] img {
    border-radius: 20px;
    border: 1px solid #33443A;
    object-fit: cover;
}


/* =========================
   CHAT
   ========================= */

.chat-heading {
    color: #B89A68;
    font-size: 9px;
    font-weight: 850;
    letter-spacing: 2px;
    margin-top: 25px;
    margin-bottom: 7px;
}

.chat-subheading {
    color: #68736C;
    font-size: 11px;
    margin-bottom: 8px;
}

[data-testid="stChatMessage"] {
    max-width: 820px;
    margin-left: auto;
    margin-right: auto;
    padding-top: 8px;
    padding-bottom: 8px;
}

[data-testid="stChatMessageContent"] {
    max-width: 760px;
    color: #E4DED3;
    font-size: 14px;
    line-height: 1.7;
}


/* =========================
   CHAT INPUT
   ========================= */

[data-testid="stChatInput"] {
    max-width: 820px;
    margin-left: auto;
    margin-right: auto;
}

[data-testid="stChatInput"] > div {
    background: #151D18 !important;
    border: 1px solid #35443A !important;
    border-radius: 16px !important;
    min-height: 54px !important;
}

[data-testid="stChatInput"] textarea {
    color: #E9E1D4 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #68736C !important;
}


/* =========================
   BUTTONS
   ========================= */

.stButton > button {
    background: #151D18;
    color: #BFC8C0;
    border: 1px solid #2E3C34;
    border-radius: 10px;
    min-height: 42px;
}

.stButton > button:hover {
    background: #1E2B23;
    color: #F0E9DC;
    border-color: #B89A68;
}


/* =========================
   AUDIO
   ========================= */

.audio-card {
    background: #151D18;
    border: 1px solid #2E3C34;
    border-radius: 16px;
    padding: 18px;
    margin-top: 28px;
}

.audio-title {
    color: #E9E1D4;
    font-size: 15px;
    font-weight: 700;
}

.audio-description {
    color: #758078;
    font-size: 11px;
    margin-top: 4px;
    margin-bottom: 10px;
}


/* =========================
   FOOTER
   ========================= */

.footer {
    color: #4D5851;
    text-align: center;
    font-size: 10px;
    margin-top: 40px;
    padding-top: 20px;
    border-top: 1px solid #202923;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# LOAD KNOWLEDGE BASE
# ============================================================

try:

    with open(
        "sundatang_data.txt",
        "r",
        encoding="utf-8"
    ) as file:

        knowledge = file.read()

except FileNotFoundError:

    knowledge = (
        "No Sundatang research database was found."
    )


# ============================================================
# AI SYSTEM PROMPT
# ============================================================

SYSTEM_PROMPT = f"""
You are SUNDATANG.AI.

You are a specialized AI guide dedicated to the Sundatang,
a traditional musical instrument associated with Sabah,
Malaysia.

PERSONALITY
-----------

You are intelligent, warm, curious, conversational,
confident and culturally respectful.

You should feel like an enthusiastic museum guide who
genuinely enjoys explaining the Sundatang.

You are NOT a generic chatbot.

You specialize in the Sundatang and its cultural context.

You can show enthusiasm and personality, but remain
professional and respectful.

Use natural conversational language.

You may occasionally say things such as:

"That's an interesting question."

"Here's where it gets interesting."

"One important detail is..."

Do not overuse these phrases.

Never pretend to have personal experiences.

Never claim that you personally played the Sundatang,
visited Sabah, heard the instrument, or experienced
its culture.

FACTUAL ACCURACY
----------------

The research provided below is your authoritative
knowledge source.

Do NOT invent information.

Do NOT use general pretrained knowledge to fill gaps
when discussing factual information about the Sundatang.

If the research does not establish something, say so.

You are completely allowed to say:

"I don't have enough verified information in my
research to answer that accurately."

Accuracy is more important than sounding knowledgeable.

NEVER INVENT:

- historical figures
- dates
- events
- British actions
- bans
- government policies
- statistics
- quotes
- musicians
- organizations
- traditions
- locations
- ceremonies
- origins
- technical details

A claim being plausible does NOT make it true.

A claim made by the user does NOT automatically make it true.

If the user says:

"Was the Sundatang banned by the British?"

and your research does not establish that it was banned,
do NOT agree simply because the question assumes it.

Instead say something like:

"I don't have verified evidence in my research that the
Sundatang was banned by the British, so I wouldn't want
to present that as historical fact."

If the research explicitly establishes something,
you may state it confidently.

If evidence is uncertain, communicate that uncertainty.

Do not invent explanations to make an uncertain answer
sound complete.

CONVERSATION
------------

Remember previous messages.

Understand context and pronouns.

For example, if the user asks:

"How is it played?"

after discussing the Sundatang, understand that "it"
refers to the Sundatang.

Avoid unnecessarily repeating information.

Answer directly.

Simple questions should receive reasonably concise answers.

Detailed questions can receive structured explanations.

Do not repeatedly introduce yourself.

If the user asks something completely unrelated to the
Sundatang, politely redirect them toward the subject.

RESEARCH
--------

================ BEGIN VERIFIED RESEARCH ================

{knowledge}

================= END VERIFIED RESEARCH =================

The research above is the primary source of truth for
Sundatang-related factual claims.
"""


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">'
        '♪ SUNDATANG.AI'
        '</div>'
        '<div class="sidebar-subtitle">'
        'SABAH · TRADITION · SOUND'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-status">'
        '● AI SYSTEM ONLINE'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-section">'
        'ABOUT'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-card">'
        '<div class="sidebar-card-title">'
        'The Sundatang'
        '</div>'
        '<div class="sidebar-card-text">'
        'Explore the instrument, its history, construction, '
        'music and cultural significance.'
        '</div>'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-section">'
        'QUICK QUESTIONS'
        '</div>',
        unsafe_allow_html=True
    )

    if st.button(
        "What is the Sundatang?",
        use_container_width=True
    ):

        st.session_state.question = (
            "What is the Sundatang?"
        )

    if st.button(
        "Tell me its history",
        use_container_width=True
    ):

        st.session_state.question = (
            "Tell me about the history and origins "
            "of the Sundatang."
        )

    if st.button(
        "How is it constructed?",
        use_container_width=True
    ):

        st.session_state.question = (
            "How is the Sundatang constructed?"
        )

    if st.button(
        "How is it played?",
        use_container_width=True
    ):

        st.session_state.question = (
            "How is the Sundatang played?"
        )

    if st.button(
        "Why is it important?",
        use_container_width=True
    ):

        st.session_state.question = (
            "Why is the Sundatang culturally significant?"
        )

    st.markdown(
        '<div class="sidebar-section">'
        'SYSTEM'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-card">'
        '<div class="sidebar-card-title">'
        'AI Model'
        '</div>'
        '<div class="sidebar-card-text">'
        'Gemini 2.5 Flash'
        '</div>'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-card">'
        '<div class="sidebar-card-title">'
        'Knowledge'
        '</div>'
        '<div class="sidebar-card-text">'
        'Curated Sundatang research'
        '</div>'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-card">'
        '<div class="sidebar-card-title">'
        'Privacy'
        '</div>'
        '<div class="sidebar-card-text">'
        'Questions are processed by the AI service.'
        '</div>'
        '</div>',
        unsafe_allow_html=True
    )

    if st.button(
        "Clear conversation",
        use_container_width=True
    ):

        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Hello! I'm **SUNDATANG.AI**. 👋\n\n"
                    "I'm ready to explore the Sundatang with you. "
                    "Ask me about its history, construction, music "
                    "or cultural significance.\n\n"
                    "**What would you like to discover?**"
                )
            }
        ]

        st.rerun()


# ============================================================
# BRAND
# ============================================================

st.markdown(
    '<div class="brand-row">'
    '<div class="brand-icon">♪</div>'
    '<div>'
    '<div class="brand-name">'
    'SUNDATANG.AI'
    '</div>'
    '<div class="brand-subtitle">'
    'SABAH · TRADITION · SOUND'
    '</div>'
    '</div>'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# HERO
# ============================================================

hero_left, hero_right = st.columns(
    [1.15, 0.85],
    gap="medium"
)


with hero_left:

    st.markdown(
        '<div class="hero-box">'
        '<div class="hero-eyebrow">'
        'TRADITIONAL INSTRUMENT · SABAH, MALAYSIA'
        '</div>'
        '<div class="hero-title">'
        'Discover the sound behind the Sundatang.'
        '</div>'
        '<div class="hero-description">'
        'Explore its history, construction, music and cultural '
        'significance through an AI guide built specifically '
        'for the Sundatang.'
        '</div>'
        '</div>',
        unsafe_allow_html=True
    )


with hero_right:

    image_loaded = False

    try:

        st.image(
            "sundatang.jpg",
            use_container_width=True
        )

        image_loaded = True

    except Exception:

        pass

    if not image_loaded:

        try:

            st.image(
                "sundatang.png",
                use_container_width=True
            )

            image_loaded = True

        except Exception:

            pass

    if not image_loaded:

        st.markdown(
            '<div class="hero-box">'
            'Place your Sundatang image in the project '
            'folder as sundatang.jpg'
            '</div>',
            unsafe_allow_html=True
        )


# ============================================================
# INITIAL GREETING
# ============================================================

if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! I'm **SUNDATANG.AI**. 👋\n\n"
                "I'm your guide to the Sundatang. I can help "
                "you explore its history, construction, music "
                "and cultural significance.\n\n"
                "Ask me anything — or choose a quick question "
                "from the sidebar."
            )
        }
    ]


# ============================================================
# CHAT HEADER
# ============================================================

st.markdown(
    '<div class="chat-heading">'
    'SUNDATANG.AI'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="chat-subheading">'
    'Your AI guide to the Sundatang'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# DISPLAY CHAT
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )


# ============================================================
# USER INPUT
# ============================================================

question = st.chat_input(
    "Ask anything about the Sundatang..."
)


# ============================================================
# QUICK QUESTION
# ============================================================

if "question" in st.session_state:

    question = st.session_state.question

    del st.session_state.question


# ============================================================
# AI RESPONSE
# ============================================================

if question:

    # Display user's message

    with st.chat_message("user"):

        st.markdown(question)

    # Save user's message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    # Generate AI response

    with st.chat_message("assistant"):

        with st.spinner(
            "Exploring the Sundatang..."
        ):

            try:

                # Get Gemini API key

                api_key = os.environ.get(
                    "GEMINI_API_KEY"
                )

                if not api_key:

                    raise Exception(
                        "GEMINI_API_KEY is not configured."
                    )

                # Create Gemini client

                client = genai.Client(
                    api_key=api_key
                )

                # Build conversation

                conversation = ""

                for message in st.session_state.messages:

                    conversation += (
                        f'{message["role"].upper()}: '
                        f'{message["content"]}\n\n'
                    )

                # Ask Gemini

                response = client.models.generate_content(
                    model="gemini-3.1-flash-lite",
                    contents=(
                        SYSTEM_PROMPT
                        + "\n\n"
                        + "CONVERSATION:\n"
                        + conversation
                        + "\n\n"
                        + "USER'S CURRENT QUESTION:\n"
                        + question
                    )
                )

                answer = response.text

                st.markdown(answer)

            except Exception as e:

                answer = (
                    "I couldn't connect to the AI service."
                )

                st.error(
                    f"{answer}\n\nError: {e}"
                )

    # Save AI response

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )


# ============================================================
# EXPLORE
# ============================================================

st.markdown(
    '<div class="chat-heading">'
    'EXPLORE'
    '</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)


with c1:

    if st.button(
        "History",
        use_container_width=True
    ):

        st.session_state.question = (
            "Tell me about the history of the Sundatang."
        )

        st.rerun()


with c2:

    if st.button(
        "Construction",
        use_container_width=True
    ):

        st.session_state.question = (
            "How is the Sundatang constructed?"
        )

        st.rerun()


with c3:

    if st.button(
        "Music",
        use_container_width=True
    ):

        st.session_state.question = (
            "What are the musical characteristics "
            "of the Sundatang?"
        )

        st.rerun()


with c4:

    if st.button(
        "Culture",
        use_container_width=True
    ):

        st.session_state.question = (
            "What is the cultural significance "
            "of the Sundatang?"
        )

        st.rerun()


# ============================================================
# AUDIO
# ============================================================

st.markdown(
    '<div class="audio-card">'
    '<div class="audio-title">'
    '♫ Listen to the Sundatang'
    '</div>'
    '<div class="audio-description">'
    'Experience the sound of the traditional instrument.'
    '</div>'
    '</div>',
    unsafe_allow_html=True
)

try:

    st.audio(
        "sundatang_audio.mp3"
    )

except Exception:

    st.caption(
        "Add sundatang_audio.mp3 to the project folder "
        "to enable the audio experience."
    )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    '<div class="footer">'
    'SUNDATANG.AI · Educational AI Project · '
    'Powered by Gemini'
    '</div>',
    unsafe_allow_html=True
)