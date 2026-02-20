import streamlit as st
import random

# Page setup
st.set_page_config(page_title="For Navya ❤️", page_icon="🌹")

# Session states for interactions
if 'no_count' not in st.session_state:
    st.session_state.no_count = 0
if 'is_forgiven' not in st.session_state:
    st.session_state.is_forgiven = False

# No options list
no_messages = [
    "No 😠", 
    "Sach mai? 🥺", 
    "Phir soch lo... 🤔", 
    "Phir ek bar phir se... 🧐", 
    "Sorry na bebe... Plzzz? 🎀", 
    "Otheeeeee... ❤️"
]

# --- CSS for Styling and Animations ---
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(to bottom, #ffdde1, #ee9ca7);
    }
    .stButton>button {
        border-radius: 30px;
        border: 2px solid #ff4b4b;
        background-color: white;
        color: #ff4b4b;
        font-weight: bold;
        width: 100%;
    }
    @keyframes fall {
        0% { transform: translateY(-10vh) rotate(0deg); opacity: 1; }
        100% { transform: translateY(100vh) rotate(360deg); opacity: 0; }
    }
    .heart {
        position: fixed;
        top: -10%;
        user-select: none;
        pointer-events: none;
        z-index: 9999;
        animation: fall 3s linear forwards;
    }
    .love-text {
        text-align: center;
        color: white;
        font-size: 40px;
        font-weight: bold;
        text-shadow: 2px 2px #ff4b4b;
    }
    </style>
    """, unsafe_allow_html=True)

# Function for heart rain
def rain_hearts(heart_type):
    heart_html = ""
    for _ in range(25):
        left = random.randint(0, 100)
        duration = random.uniform(2, 4)
        size = random.randint(20, 40)
        heart_html += f'<div class="heart" style="left:{left}%; animation-duration:{duration}s; font-size:{size}px;">{heart_type}</div>'
    st.markdown(heart_html, unsafe_allow_html=True)

# --- Logic ---

if not st.session_state.is_forgiven:
    st.markdown("<h1 style='text-align: center; color: white;'>Hi Navya... ❤️</h1>", unsafe_allow_html=True)
    st.write("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Yes, Maaf kiya! 😍"):
            st.session_state.is_forgiven = True
            st.rerun()

    with col2:
        if st.session_state.no_count < len(no_messages):
            current_text = no_messages[st.session_state.no_count]
            if st.button(current_text):
                if "Otheeeeee" in current_text:
                    st.session_state.is_forgiven = True
                else:
                    # Har "No" option par broken heart ka rain
                    rain_hearts("💔")
                    st.session_state.no_count += 1
                st.rerun()
        else:
            st.write("Please maaf kar do... 🥺")

else:
    # --- Jab wo Maaf kar de (Yes/Otheeeee) ---
    rain_hearts("❤️")
    st.balloons()
    
    st.markdown("<div class='love-text'>I LOVE U NAVYA SO MUCH ❤️</div>", unsafe_allow_html=True)
    
    # Video Auto-play logic
    # Make sure 'navya_video.mp4' is in the same folder on GitHub
    try:
        video_file = open('navya_video.mp4', 'rb')
        video_bytes = video_file.read()
        # autoplay=True ensures video starts immediately
        st.video(video_bytes, autoplay=True, loop=True)
    except FileNotFoundError:
        st.error("Video file 'navya_video.mp4' nahi mili. GitHub par upload karein.")

    st.markdown("<h3 style='text-align: center; color: white;'>Aryan ❤️ Navya</h3>", unsafe_allow_html=True)
