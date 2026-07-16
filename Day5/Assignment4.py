import streamlit as st
import requests
import urllib.parse
import random

st.set_page_config(page_title="My AI Image Generator", page_icon="🎨")

st.title("🎨 MY AI IMAGE GENERATOR")

# ---------------- Sidebar ---------------- #
st.sidebar.header("⚙️ SETTINGS")

art_style = st.sidebar.selectbox(
    "Select Desired Art Style",
    ["Photorealistic", "Anime", "Vintage Victorian", "Sketch", "3D Render"]
)

width = st.sidebar.slider(
    "Image Width",
    min_value=256,
    max_value=1024,
    value=768
)

height = st.sidebar.slider(
    "Image Height",
    min_value=256,
    max_value=1024,
    value=768
)

magic_enhance = st.sidebar.checkbox("✨ Enable Magic Enhance")

# ---------------- Random Prompts ---------------- #
surprise_prompts = [
    "An astronaut riding a horse on Mars",
    "A cyberpunk street food vendor in Tokyo",
    "A magical castle floating above the clouds",
    "A giant panda working as a chef in Paris",
    "A futuristic underwater city with glowing whales"
]

# ---------------- User Prompt ---------------- #
user_prompt = st.text_input("Describe the image you want to generate")

# Function to Generate Image
def generate_image(prompt):

    full_prompt = f"{prompt}, art style: {art_style}"

    # Task 3 - Magic Enhance
    if magic_enhance:
        full_prompt += ", masterpiece, 8k resolution, highly detailed, trending on artstation, unreal engine 5 render"

    encoded_prompt = urllib.parse.quote(full_prompt)

    # Task 1 - Width & Height URL Parameters
    url = (
        f"https://image.pollinations.ai/prompt/"
        f"{encoded_prompt}?width={width}&height={height}"
    )

    with st.spinner("🎨 Rendering the image..."):

        response = requests.get(url, timeout=60)

        if response.status_code == 200:

            st.success("✅ Image Generated Successfully!")

            st.image(
                response.content,
                caption=full_prompt,
                use_container_width=True
            )

            # Task 2 - Correct File Name
            st.download_button(
                label="📥 Download Image",
                data=response.content,
                file_name=f"{art_style}_image.png",
                mime="image/png"
            )

        else:
            st.error(f"❌ API Error: {response.status_code}")


# ---------------- Buttons ---------------- #

col1, col2 = st.columns(2)

with col1:
    if st.button("🎨 Generate Image"):
        if user_prompt.strip():
            generate_image(user_prompt)
        else:
            st.warning("⚠️ Please enter a prompt first.")

with col2:
    if st.button("🎲 Surprise Me!"):
        random_prompt = random.choice(surprise_prompts)

        st.info(f"🎲 Surprise Prompt:\n\n**{random_prompt}**")

        generate_image(random_prompt)