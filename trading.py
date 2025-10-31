import streamlit as st

st.set_page_config(page_title="Non-Liquid Option Simulation", layout="centered")

st.title("💹 Non-Liquid Option Manipulation Simulation (No Graph)")

st.markdown("""
This simulation shows how a **non-liquid option market** can be manipulated when 
an **algorithm acts as both buyer and seller**.
""")

# --- User Inputs ---
fair_price = st.number_input("Fair Price of Option", 10.0, 200.0, 40.0, 1.0)
initial_bid = st.number_input("Initial Algo Buy (Bid)", 0.0, fair_price, 20.0, 1.0)
initial_ask = st.number_input("Initial Algo Sell (Ask)", fair_price, 200.0, 80.0, 1.0)
human_start_bid = st.number_input("Human Starts Buying At", initial_bid + 1, fair_price, 21.0, 1.0)
human_chase_step = st.slider("Human Chase Step (each round)", 1, 10, 5)
spread = st.slider("Algo Spread (around bid)", 1, 20, 5)

if st.button("Run Simulation"):
    algo_bid = initial_bid
    algo_ask = initial_ask
    human_bid = human_start_bid
    steps = []

    steps.append({
        "Step": 0,
        "Action": "Initial Market",
        "Algo Bid": algo_bid,
        "Algo Ask": algo_ask,
        "Human Bid": "-"
    })

    step = 1
    # Algo and human interaction loop
    while human_bid < 1.2 * fair_price:
        algo_bid = human_bid + 1
        algo_ask = algo_bid + spread
        steps.append({
            "Step": step,
            "Action": "Algo Raises",
            "Algo Bid": algo_bid,
            "Algo Ask": algo_ask,
            "Human Bid": human_bid
        })
        human_bid += human_chase_step
        step += 1

    # Algo sells to human
    sell_price = 1.2 * fair_price
    steps.append({
        "Step": step,
        "Action": "Algo Sells to Human",
        "Algo Bid": sell_price,
        "Algo Ask": sell_price,
        "Human Bid": sell_price
    })

    # Reset
    steps.append({
        "Step": step + 1,
        "Action": "Algo Resets Market",
        "Algo Bid": initial_bid,
        "Algo Ask": initial_ask,
        "Human Bid": "-"
    })

    st.subheader("📊 Simulation Steps")
    st.table(steps)

    # Final summary
    st.subheader("📉 Outcome Summary")
    human_loss = sell_price - fair_price
    st.write(f"**Algo sold at:** {sell_price:.2f}")
    st.write(f"**Fair price:** {fair_price:.2f}")
    st.write(f"**Human immediate loss:** {human_loss:.2f} per option")
    st.info("This demonstrates how a manipulative algorithm can fake liquidity and trap a human buyer at inflated prices.")
