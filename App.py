import streamlit as st
import pandas as pd
from datetime import datetime

# --- APP CONFIG & STYLING ---
st.set_page_config(page_title="Securehire SG", layout="wide")

# Custom CSS to mimic PLRD Card "Patterns" and Security aesthetic
st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    .stApp { border: 5px solid #1a237e; } /* Navy border like PLRD */
    .sidebar .sidebar-content { background-image: linear-gradient(#1a237e, #000000); }
    h1 { color: #1a237e; border-bottom: 2px solid #ffd700; }
    </style>
    """, unsafe_allow_html=True)

# --- SESSION STATE (MOCK DATABASE) ---
if 'user_type' not in st.session_state:
    st.session_state.user_type = None

# --- SIDEBAR NAVIGATION ---
st.sidebar.title("🛡️ Securehire")
st.sidebar.subheader("Singapore's Security Portal")

if not st.session_state.user_type:
    role = st.sidebar.radio("Login as:", ["Employee (Officer)", "Employer (Agency)"])
    if st.sidebar.button("Enter App"):
        st.session_state.user_type = role
else:
    if st.sidebar.button("Switch Account/Logout"):
        st.session_state.user_type = None
        st.rerun()

# --- MAIN INTERFACE ---
if st.session_state.user_type == "Employee (Officer)":
    st.title("Welcome, Officer")
    
    tabs = st.tabs(["Job Board", "My Profile", "Earnings", "Industry News"])

    with tabs[0]: # Job Board
        st.header("Active Listings")
        category = st.selectbox("Category", ["Ad-hoc / Short-term", "Full-time", "Others"])
        
        # Example Ad-hoc Listing Card
        with st.container():
            st.info("🚨 **URGENT: Security Officer (SO)**")
            col1, col2 = st.columns(2)
            with col1:
                st.write("**Location:** Marina Bay Sands (Tower 3)")
                st.write("**Property:** Integrated Resort")
                st.write("**Payment:** $140 Nett")
            with col2:
                st.write("**Attire:** Full No. 4 / Formal")
                st.write("**Date:** Tonight (20:00 - 08:00)")
            
            if st.button("Apply Now (5min Timer Starts)"):
                st.success("Application sent! Employer has 5 mins to accept.")

    with tabs[1]: # Profile
        st.header("My Digital ID & Documents")
        st.warning("Note: Your NRIC and PLRD details are only visible to employers after job acceptance.")
        
        pwm_rank = st.selectbox("Current PWM Rank", ["SO", "SSO", "SPO", "SOV", "SSOV"])
        name = st.text_input("Full Name (as per NRIC)")
        contact = st.text_input("Mobile Number")
        
        st.file_uploader("Upload PLRD Card (Front)", type=['jpg', 'png'])
        st.file_uploader("Upload NRIC/FIN (Front & Back)", type=['jpg', 'png'])
        st.file_uploader("Bank Statement Screenshot (Account details)", type=['jpg', 'png'])
        
        st.write(f"**Current Cancellation Rating:** ⭐ 4.8/5")

    with tabs[2]: # Earnings
        st.header("Payout Records")
        date_filter = st.date_input("Filter by Date Range", [])
        st.metric("Total Earned", "$1,240.00")
        # Placeholder for transaction table
        df = pd.DataFrame({'Date': ['2024-05-01'], 'Job': ['Ad-hoc @ Jurong'], 'Amount': ['$120']})
        st.table(df)

    with tabs[3]: # News Dashboard
        st.header("Industry Developments")
        st.write("🔗 [Union of Security Employees (USE)](https://use.org.sg)")
        st.write("🔗 [MHA PWM Website](https://mha.gov.sg)")
        st.divider()
        st.markdown("### Latest News")
        st.info("New PWM Wage increments effective from 2024. [Read More...]")

elif st.session_state.user_type == "Employer (Agency)":
    st.title("Agency Dashboard")
    
    with st.expander("➕ Post New Ad-hoc Listing"):
        with st.form("job_post"):
            st.text_input("Company Name (Required)*")
            st.text_input("License Number (Required)*")
            st.selectbox("Rank Required", ["SO", "SSO", "SPO"])
            st.text_area("Exact Location / Landmark")
            st.number_input("Payment Amount ($)", min_value=0)
            st.radio("Payment Type", ["Nett", "Gross"])
            st.date_input("Deployment Date")
            st.form_submit_button("Post Job")

# --- FOOTER ---
st.sidebar.divider()
st.sidebar.write("📩 [Support Feedback](mailto:your-email@example.com)")
