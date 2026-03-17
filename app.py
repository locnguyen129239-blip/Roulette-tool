
import streamlit as st
import random
import time

st.set_page_config(page_title="Roulette Neighbours Pro", layout="centered")

st.title("🎰 Roulette Neighbours PRO")

# European wheel
wheel = [0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,
         5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26]

# Init state
if "balance" not in st.session_state:
    st.session_state.balance = 20.0
if "center" not in st.session_state:
    st.session_state.center = random.choice(wheel)
if "last_result" not in st.session_state:
    st.session_state.last_result = None
if "lose_streak" not in st.session_state:
    st.session_state.lose_streak = 0

bet = 2.5
profit = 15.5

# Function: neighbours 2
def get_neighbours(center):
    idx = wheel.index(center)
    return [wheel[(idx+i) % len(wheel)] for i in range(-2,3)]

neigh = get_neighbours(st.session_state.center)

# Display
st.subheader("🎯 Your Neighbours (2)")
st.write(neigh)

st.subheader("💰 Balance")
st.write(f"${round(st.session_state.balance,2)}")

# Spin button
if st.button("🎡 SPIN"):
    placeholder = st.empty()

    # Fake animation
    for _ in range(15):
        fake = random.choice(wheel)
        placeholder.write(f"Spinning... {fake}")
        time.sleep(0.05)

    result = random.choice(wheel)
    st.session_state.last_result = result

    placeholder.write(f"🎯 Result: {result}")

    # Check win/lose
    if result in neigh:
        st.success("✅ WIN!")
        st.session_state.balance += profit
        st.session_state.lose_streak = 0
    else:
        st.error("❌ LOSE!")
        st.session_state.balance -= bet
        st.session_state.lose_streak += 1

# Show result
if st.session_state.last_result is not None:
    st.write(f"Last number: {st.session_state.last_result}")

# Change center
if st.button("🔄 Change Neighbour Center"):
    st.session_state.center = random.choice(wheel)

# Stats
st.write(f"📉 Lose streak: {st.session_state.lose_streak}")

# Alerts
if st.session_state.lose_streak == 3:
    st.warning("⚠️ 3 losses!")

if st.session_state.lose_streak >= 5:
    st.error("🛑 STOP! 5 losses!")

if st.session_state.balance >= 25:
    st.success("🎯 Target reached! STOP!")

if st.session_state.balance <= 5:
    st.error("🛑 Low balance! STOP!")
