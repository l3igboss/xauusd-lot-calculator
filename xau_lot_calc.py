import streamlit as st

st.title("📊 XAUUSD Lot Size Calculator")

# Inputs
risk = st.number_input("Risk Amount (USD)", min_value=1.0, step=1.0)
entry = st.number_input("Entry Price", min_value=1.0, step=0.1)
stop = st.number_input("Stop Loss Price", min_value=1.0, step=0.1)
target = st.number_input("Target Price", min_value=1.0, step=0.1)

# Contract size (adjust if broker differs)
contract_size = 100  

# Calculations
delta_p = abs(entry - stop)
lot_size = risk / (delta_p * contract_size) if delta_p > 0 else 0
reward = abs(target - entry) * contract_size * lot_size
rr_ratio = reward / risk if risk > 0 else 0

# Output
st.write(f"✅ Lot Size: {lot_size:.2f}")
st.write(f"🎯 Reward: ${reward:.2f}")
st.write(f"⚖️ R:R Ratio: {rr_ratio:.2f}")
