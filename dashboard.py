if page == "Home":

    st.title(
        "Traffic Signal Optimization using Q-Learning"
    )

    st.write(
        """
        This project uses Reinforcement Learning
        (Q-Learning) to optimize traffic signal timing
        and reduce traffic congestion dynamically.
        """
    )

    st.header("Project Overview")

    st.subheader("Problem")

    st.write(
        """
        Traditional traffic signals use fixed timers
        and cannot adapt to changing traffic conditions.
        """
    )

    st.subheader("Solution")

    st.write(
        """
        A Q-Learning agent learns optimal traffic
        signal decisions based on real-time traffic density.
        """
    )

    st.header("Traffic Signal Actions")

    st.write("Action 0 → North-South Green")

    st.write("Action 1 → East-West Green")

    st.header("RL Workflow")

    st.markdown(
        """
        Traffic State  
        ↓  
        Q-Learning Agent  
        ↓  
        Traffic Signal Decision  
        ↓  
        Reward Calculation  
        ↓  
        Learning Update
        """
    )

    st.header("Interactive Traffic Simulation")

    if st.button("Generate Traffic"):

        traffic = generate_traffic()

        st.write(traffic)