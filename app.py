import streamlit as st

# Title
st.title("AI Insurance for Gig Workers")

# Input
weather = st.selectbox(
    "Select Weather Condition",
    ["normal", "rain", "heat", "pollution", "flood", "storm"]
)

# Premium calculation
def calculate_premium(weather):
    base = 100
    if weather == "rain":
        base += 20
    elif weather == "heat":
        base += 15
    elif weather == "pollution":
        base += 25
    return base

# Risk check
def check_risk(weather):
    return weather in ["rain", "flood", "storm"]

# Buttons
if st.button("Calculate Premium"):
    premium = calculate_premium(weather)
    st.success(f"Weekly Premium: ₹{premium}")

if st.button("Check Claim"):
    if check_risk(weather):
        st.success("✅ Claim Approved! ₹500")
    else:
        st.error("❌ Claim Rejected")