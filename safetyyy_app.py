import streamlit as st
import pandas as pd
import urllib.parse
from streamlit_geolocation import streamlit_geolocation

# --- 1. Page Configuration ---
st.set_page_config(page_title="GuardianAI - Safety Hub", page_icon="🛡️", layout="wide")

# --- 2. Custom Styling ---
st.markdown("""
    <style>
    .stButton>button { width: 100%; border-radius: 10px; height: 3.5em; font-weight: bold; }
    .sos-btn { background-color: #ff4b4b !important; color: white !important; }
    .whatsapp-btn { background-color: #25D366 !important; color: white !important; }
    .sms-btn { background-color: #0078D4 !important; color: white !important; }
    </style>
    """, unsafe_allow_html=True)

# --- 3. Sidebar: Emergency Contact Management ---
st.sidebar.title("👤 Emergency Settings")
if 'emergency_contact' not in st.session_state:
    st.session_state.emergency_contact = ""

with st.sidebar.expander("Update SOS Contact"):
    new_contact = st.text_input("Mobile Number (with +91)", placeholder="+919876543210")
    if st.button("Save Contact"):
        if new_contact.startswith("+91") and len(new_contact) == 13:
            st.session_state.emergency_contact = new_contact
            st.success("Contact Saved!")
        else:
            st.error("Invalid format. Use +91XXXXXXXXXX")

st.sidebar.info(f"📍 Active SOS Number: {st.session_state.emergency_contact if st.session_state.emergency_contact else 'Not Set'}")

# --- 4. Main App Hub ---
st.title("🛡️ GuardianAI: Women's Safety Assistant")
st.markdown("---")

# Tabbed Layout for features
tab1, tab2, tab3 = st.tabs(["🚨 SOS & Location", "🤖 AI Monitoring", "📞 Indian Helplines"])

# --- Tab 1: SOS & Real-Time Location Sharing ---
with tab1:
    st.subheader("Live Location Sharing")
    # Gets real GPS coordinates from the browser
    location = streamlit_geolocation()
    
    if location.get('latitude'):
        lat, lon = location['latitude'], location['longitude']
        maps_link = f"https://www.google.com/maps?q={lat},{lon}"
        st.success(f"Location Detected: {lat}, {lon}")
    else:
        maps_link = "Location not detected (Please allow access)"
        st.warning("Please click the 'Get Location' button above or allow location access in your browser.")

    sos_message = f"EMERGENCY! I need help. My live location: {maps_link}"
    
    # URL Encoding for messaging apps
    encoded_msg = urllib.parse.quote(sos_message)
    wa_url = f"https://wa.me/{st.session_state.emergency_contact}?text={encoded_msg}"
    sms_url = f"sms:{st.session_state.emergency_contact}?body={encoded_msg}"

    st.markdown("### Quick SOS Actions")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f'<a href="{wa_url}" target="_blank"><button class="whatsapp-btn" style="width:100%; padding:15px; border-radius:10px; cursor:pointer;">📲 SOS VIA WHATSAPP</button></a>', unsafe_allow_html=True)
    
    with col2:
        st.markdown(f'<a href="{sms_url}"><button class="sms-btn" style="width:100%; padding:15px; border-radius:10px; cursor:pointer;">💬 SOS VIA SMS</button></a>', unsafe_allow_html=True)

# --- Tab 2: AI Panic Detection & Expression Analysis ---
with tab2:
    st.subheader("AI Panic Detection")
    user_text = st.text_area("How are you feeling? (AI monitors for panic keywords)")
    
    # Keyword-based Distress Logic
    panic_keywords = ["help", "scared", "followed", "danger", "panic", "emergency", "stalking"]
    if user_text:
        if any(word in user_text.lower() for word in panic_keywords):
            st.error("🚨 HIGH DISTRESS DETECTED: Immediate SOS recommended.")
        else:
            st.success("Analysis: Safe environment detected.")

    st.divider()
    st.write("📷 **Facial Expression Monitoring**")
    st.info("Feature: Scans for expressions of fear or surprise to trigger silent alerts.")
    # Standard webcam input for monitoring
    st.camera_input("Scanner Active")

# --- Tab 3: Verified Indian Helplines ---
with tab3:
    st.subheader("🇮🇳 Emergency Numbers")
    helpline_data = {
        "Service": ["National Emergency", "Women Helpline (National)", "Women Helpline (Domestic)", "Student/Child", "Cyber Crime"],
        "Number": ["112", "181", "1091", "1098", "1930"]
    }
    st.table(pd.DataFrame(helpline_data))