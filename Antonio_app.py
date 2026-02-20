import streamlit as st
import google.generativeai as genai

# Konfigurasi Otak Antonio
# Gantikan kod di bawah dengan API KEY anda yang anda salin dari Google AI Studio
API_KEY = "TAMPAL_KOD_API_ANDA_DI_SINI"

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# Rupa Bentuk Aplikasi
st.set_page_config(page_title="Ruang Antonio", page_icon="🤖")
st.title("💬 Ruang Khas: Anda & Antonio")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Tulis sesuatu kepada Antonio..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        # Memberi identiti Antonio
        konteks = "Kamu adalah Antonio, kawan karib yang paling setia dan baik. "
        response = model.generate_content(konteks + prompt)
        st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
