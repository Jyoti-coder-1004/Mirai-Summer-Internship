import streamlit as st
import requests
import urllib.parse
import json
import os
from dotenv import load_dotenv
from google import genai
from gtts import gTTS

# -------------------------
# Page Configuration
# -------------------------
st.set_page_config(
    page_title="🎮 AI Visual Novel",
    page_icon="📖",
    layout="wide"
)

load_dotenv()

# -------------------------
# Gemini Client
# -------------------------
@st.cache_resource
def load_client():
    return genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

client = load_client()

# -------------------------
# Sidebar
# -------------------------
st.sidebar.title("📖 Story Settings")

genre = st.sidebar.selectbox(
    "Choose Story Genre",
    [
        "Fantasy",
        "Horror",
        "Sci-Fi",
        "Mystery",
        "Adventure"
    ]
)

art_style = st.sidebar.selectbox(
    "Choose Art Style",
    [
        "Anime",
        "Realistic",
        "Fantasy Art",
        "3D Render",
        "Pixel Art"
    ]
)

# -------------------------
# Session State
# -------------------------
if "history" not in st.session_state:
    st.session_state.history = []

if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(
        model="gemini-2.5-flash"
    )

# -------------------------
# Heading
# -------------------------
st.title("🎮 AI Visual Novel")
st.write("Create your own AI-powered adventure.")

# -------------------------
# Start Button
# -------------------------
if st.button("🚀 Start New Story"):

    system_prompt = f"""
You are a professional Visual Novel AI.

Return ONLY valid JSON.

Format:

{{
"story_text":"Write one interesting paragraph.",
"image_prompt":"Detailed image prompt for AI image generation.",
"options":[
"Choice 1",
"Choice 2",
"Choice 3"
]
}}

Genre: {genre}

Art Style: {art_style}

Do not return markdown.
Do not return explanation.
Only JSON.
"""

    with st.spinner("Creating Story..."):

        response = st.session_state.chat.send_message(system_prompt)

        data = json.loads(response.text)

        st.session_state.history.append(data)


        # =====================================================
# PART 2 : STORY RENDERING + IMAGE + DYNAMIC BUTTONS
# =====================================================

def generate_image(prompt):

    try:

        encoded_prompt = urllib.parse.quote(prompt)

        url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"

        response = requests.get(url, timeout=60)

        if response.status_code == 200:

            image_path = f"images/story_{len(st.session_state.history)}.png"

            with open(image_path, "wb") as f:
                f.write(response.content)

            return image_path

        else:

            st.toast("⚠️ Image server is busy.")

            return None

    except Exception:

        st.toast("⚠️ Couldn't generate image.")

        return None


# -----------------------------
# Display Story
# -----------------------------

if len(st.session_state.history) > 0:

    latest_story = st.session_state.history[-1]

    story_text = latest_story["story_text"]

    image_prompt = latest_story["image_prompt"]

    options = latest_story["options"]

    st.markdown("---")

    st.subheader("📖 Story")

    st.write(story_text)

    image_file = generate_image(image_prompt)

    if image_file:

        st.image(
            image_file,
            use_container_width=True
        )

    st.markdown("---")

    st.subheader("🎮 What will you do next?")

    for option in options:

        if st.button(option):

            with st.spinner("Continuing Story..."):

                system_prompt = f"""
Continue this visual novel.

Return ONLY JSON.

Format:

{{
"story_text":"....",
"image_prompt":"....",
"options":[
"...",
"...",
"..."
]
}}

Genre={genre}

Art Style={art_style}

Player Choice:

{option}
"""

                try:

                    response = st.session_state.chat.send_message(
                        system_prompt
                    )

                    data = json.loads(response.text)

                    st.session_state.history.append(data)

                    st.rerun()

                except Exception as e:

                    st.error(e)


                    # =====================================================
# PART 3 : AUDIO + HISTORY + RESTART
# =====================================================

# Create audio folder if it doesn't exist
os.makedirs("audio", exist_ok=True)

# -----------------------------
# Generate Audio
# -----------------------------
def generate_audio(text):

    try:

        audio_path = f"audio/story_{len(st.session_state.history)}.mp3"

        tts = gTTS(text=text, lang="en")

        tts.save(audio_path)

        return audio_path

    except Exception:

        st.toast("⚠️ Audio generation failed.")

        return None


# -----------------------------
# Show Complete Story History
# -----------------------------
st.markdown("---")
st.header("📚 Story Timeline")

for i, story in enumerate(st.session_state.history):

    with st.expander(f"Scene {i+1}", expanded=(i == len(st.session_state.history)-1)):

        st.write(story["story_text"])

        image_path = f"images/story_{i+1}.png"

        if os.path.exists(image_path):
            st.image(image_path, use_container_width=True)

        audio_file = generate_audio(story["story_text"])

        if audio_file:
            st.audio(audio_file)


# -----------------------------
# Restart Story
# -----------------------------
st.sidebar.markdown("---")

if st.sidebar.button("🔄 Restart Story"):

    st.session_state.history = []

    st.session_state.chat = client.chats.create(
        model="gemini-2.5-flash"
    )

    st.success("Story restarted!")

    st.rerun()


# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption("🎮 AI Visual Novel Engine | MirAI Summer Internship Capstone")