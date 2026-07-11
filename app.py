import streamlit as st
import pickle
import pandas as pd
import os
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from simulation import generate_traffic

# ----------------------------------
# PAGE CONFIG
# ----------------------------------

st.set_page_config(
    page_title="Traffic Signal Optimization",
    page_icon="🚦",
    layout="wide"
)

# ----------------------------------
# FUNCTIONS
# ----------------------------------

def load_q_table():
    try:
        with open("models/q_table.pkl", "rb") as f:
            return pickle.load(f)
    except:
        return {}


def discretize(queue):

    if queue <= 5:
        return 0

    elif queue <= 10:
        return 1

    else:
        return 2


def get_rl_action(state, q_table):

    q0 = q_table.get((state, 0), 0)
    q1 = q_table.get((state, 1), 0)

    if q0 >= q1:
        return 0

    return 1


# ----------------------------------
# TITLE
# ----------------------------------

st.title("🚦 Traffic Signal Optimization using Q-Learning")

st.markdown("""
This project uses Reinforcement Learning (Q-Learning)
to optimize traffic signal timing and reduce congestion.
""")

# ----------------------------------
# SIDEBAR
# ----------------------------------

page = st.sidebar.selectbox(
    "Navigation",
    [
        "Home",
        "Model Details",
        "Performance",
        "Traffic Simulation",
        "3D Traffic Analytics",
        "Charts"
    ]
)

# ----------------------------------
# HOME PAGE
# ----------------------------------

if page == "Home":

    st.header("Project Overview")

    st.write("""
    Traditional traffic signals use fixed timing,
    which often leads to congestion and unnecessary waiting.

    This project uses Reinforcement Learning (Q-Learning)
    to learn intelligent traffic signal decisions based on
    current traffic conditions.
    """)

    st.subheader("Workflow")

    st.code("""
Traffic State
      ↓
Q-Learning Agent
      ↓
Choose Signal
      ↓
Receive Reward
      ↓
Update Q-Table
      ↓
Learn Better Action
""")

    st.subheader("Project Features")

    st.markdown("""
✅ Custom Traffic Environment

✅ Q-Learning Agent

✅ Reinforcement Learning

✅ Performance Evaluation

✅ Streamlit Dashboard

✅ Real-Time Traffic Simulation

✅ Traffic Signal Optimization
""")

# ----------------------------------
# MODEL DETAILS
# ----------------------------------

elif page == "Model Details":

    st.header("Model Information")

    model_df = pd.DataFrame({
        "Parameter": [
            "Algorithm",
            "Learning Rate",
            "Discount Factor",
            "Exploration Rate",
            "Episodes"
        ],
        "Value": [
            "Q-Learning",
            "0.1",
            "0.95",
            "0.2",
            "5000"
        ]
    })

    st.table(model_df)

# ----------------------------------
# PERFORMANCE PAGE
# ----------------------------------

elif page == "Performance":

    st.header("📊 Performance Metrics")

    try:

        base_dir = os.path.dirname(
            os.path.abspath(__file__)
        )

        csv_path = os.path.join(
            base_dir,
            "results",
            "evaluation_results.csv"
        )

        df = pd.read_csv(csv_path)

        fixed_queue = float(
            df.loc[
                df["Metric"] == "Avg Queue",
                "Fixed_Time"
            ].values[0]
        )

        rl_queue = float(
            df.loc[
                df["Metric"] == "Avg Queue",
                "RL"
            ].values[0]
        )

        improvement = (
            (fixed_queue - rl_queue)
            / fixed_queue
        ) * 100

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Fixed-Time Queue",
                f"{fixed_queue:.2f}"
            )

        with col2:
            st.metric(
                "RL Queue",
                f"{rl_queue:.2f}"
            )

        with col3:
            st.metric(
                "Improvement %",
                f"{improvement:.2f}%"
            )

        st.success(
            f"Traffic congestion reduced by {improvement:.2f}%"
        )

        st.subheader("Evaluation Results")

        st.dataframe(
            df,
            use_container_width=True
        )

    except Exception as e:

        st.error(
            f"Error loading evaluation results: {e}"
        )

# ----------------------------------
# TRAFFIC SIMULATION
# ----------------------------------

elif page == "Traffic Simulation":

    st.header("🚗 Live Traffic Simulation")

    if st.button("Generate Traffic"):

        traffic = generate_traffic()

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "North",
                traffic["North"]
            )

            st.metric(
                "South",
                traffic["South"]
            )

        with col2:

            st.metric(
                "East",
                traffic["East"]
            )

            st.metric(
                "West",
                traffic["West"]
            )

        q_table = load_q_table()

        state = (
            discretize(traffic["North"]),
            discretize(traffic["South"]),
            discretize(traffic["East"]),
            discretize(traffic["West"])
        )

        action = get_rl_action(
            state,
            q_table
        )

        st.info(
            f"Current RL State: {state}"
        )

        if action == 0:

            st.success(
                "🟢 RL Agent Decision: North-South Green"
            )

        else:

            st.success(
                "🟢 RL Agent Decision: East-West Green"
            )

# ----------------------------------
# 3D ANALYTICS
# ----------------------------------

elif page == "3D Traffic Analytics":

    st.header("🚗 3D Traffic Density Visualization")

    traffic = generate_traffic()

    directions = [
        "North",
        "South",
        "East",
        "West"
    ]

    values = [
        traffic["North"],
        traffic["South"],
        traffic["East"],
        traffic["West"]
    ]

    fig = go.Figure(
        data=[
            go.Scatter3d(
                x=[1, 2, 3, 4],
                y=values,
                z=np.random.randint(
                    1,
                    10,
                    4
                ),
                mode="markers+text",
                text=directions,
                marker=dict(
                    size=12,
                    color=values,
                    colorscale="Viridis"
                )
            )
        ]
    )

    fig.update_layout(
        height=700,
        title="3D Traffic Density"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    heat_df = pd.DataFrame(
        {
            "Direction": directions,
            "Vehicles": values
        }
    )

    fig2 = px.bar(
        heat_df,
        x="Direction",
        y="Vehicles",
        title="Traffic Density"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ----------------------------------
# CHARTS PAGE
# ----------------------------------

elif page == "Charts":

    st.header("📈 Project Charts")

    chart_files = [
        (
            "reward_curve.png",
            "Training Reward Curve"
        ),
        (
            "queue_comparison.png",
            "Queue Comparison"
        ),
        (
            "reward_comparison.png",
            "Reward Comparison"
        )
    ]

    for file_name, title in chart_files:

        file_path = os.path.join(
            "results",
            file_name
        )

        if os.path.exists(file_path):

            st.image(
                file_path,
                caption=title,
                use_container_width=True
            )

        else:

            st.warning(
                f"{file_name} not found"
            )
