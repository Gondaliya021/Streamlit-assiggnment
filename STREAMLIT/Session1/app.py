import datetime
import streamlit as st

st.title("Chai Tapri")

st.header("Menu")

st.markdown("""
- **Masala Chai** - Rs 20
- Ginger Tea - Rs 25
- **Elaichi Chai** - Rs 30
- Bun Maska - Rs 35
- Samosa - Rs 15
- Cold Coffee - Rs 60
""")

st.write("Opening hours: 7 AM to 10 PM, every day")

now = datetime.datetime.now().strftime("%H:%M:%S")
st.write("Last updated: " + now)

st.caption("Made by Your Name")
