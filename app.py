import streamlit as st
from src.views import render_home,render_macro_trends,render_customer_behavior,render_regional_performance
import os
import requests
from dotenv import load_dotenv
load_dotenv()
st.set_page_config(
    page_title="Olist Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(
    """
    <style>
        .block-container {
            padding-left: 3rem;
            padding-right: 3rem;
            max-width: 100%;
        }
    </style>
""",
    unsafe_allow_html=True,
)
st.sidebar.title("Olist Analytics")
st.sidebar.markdown("Hi! I’m Tuba, exploring Data Analytics and Machine Learning.")
select_options = st.sidebar.radio(
    'choose a section' ,
    ('Home','Macro Trends','Customer Behavior',
     'Regional Performance'),index=None)
if select_options == 'Home':
    render_home()
elif select_options == 'Macro Trends':
    render_macro_trends()
elif select_options == 'Customer Behavior':
    render_customer_behavior()
elif select_options == 'Regional Performance':
    render_regional_performance()
else :
    render_home()
st.sidebar.markdown("""🔗 **Portfolio & Code:**\n
- 📁 [GitHub Portfolio](https://github.com/alaleh-ek8)\n
- 🌐 [Professional Network (LinkedIn)](https://www.linkedin.com/in/alaleh-ek/)\n
- 📩 [Contact via Gmail](mailto:tuba.ek2002@gmail.com)
""")
@st.fragment
def feedback_section():
    with st.sidebar.expander("💡 **Share Feedback**"):
        with st.form("feedback_form", clear_on_submit=True):
            feedback_text = st.text_area("Found a bug or have an idea? I’d love to hear from you")
            submitted = st.form_submit_button("Submit")
        if submitted:
            if not feedback_text.strip():
                st.warning("Please enter your feedback before submitting.")
            else:
                access_key = st.secrets["WEB3FORMS_ACCESS_KEY"]
                payload = {
                    "access_key": access_key,
                    "message": feedback_text,
                    "subject": "New Feedback - Olist Analytics Dashboard",
                    "from_name": "Tuba Dashboard Visitor"
                }
                headers = {
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
                }

                try:
                    response = requests.post(
                        "https://api.web3forms.com/submit",
                        json=payload,
                        headers=headers
                    )
                    result = response.json()

                    if result.get("success"):
                        st.success("Thank you! Your feedback has been sent successfully. ✨")
                    else:
                        st.error(f"Error: {result.get('message', 'Unknown error')} | Key found: {bool(access_key)}")
                except Exception as e:
                    st.error("Connection error. Please check your internet.")
feedback_section()