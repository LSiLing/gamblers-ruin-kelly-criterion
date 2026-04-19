import random
import streamlit as st
import matplotlib.pyplot as plt

def simulate_gambler(capital, goal, p, n_simulations):

    """
        Runs n_simulations gambler paths. Returns a list of lists with capital history per simulation.
    """

    simulation_results = []
    starting_capital = capital
    for i in range(n_simulations):
        capital = starting_capital
        capital_history = [starting_capital]
        while capital != 0 and capital != goal:
            coin_toss = random.random()
            if coin_toss < p:
                capital += 1
                capital_history.append(capital)
            else:
                capital -= 1
                capital_history.append(capital)
            if capital == 0 or capital == goal:
                simulation_results.append(capital_history)
                break
    return simulation_results

def analyze_results(simulation_results):

    """
        Analyzes simulation results. Returns a dict with ruin_rate, success_rate and avg_rounds.
    """

    bankruptcies = sum([1 for s in simulation_results if s[-1] == 0])
    ruin_rate = (bankruptcies / len(simulation_results)) * 100
    success_rate = (100 - ruin_rate)
    all_sym_n = sum(len(s) for s in simulation_results)
    avg_rounds = all_sym_n / len(simulation_results)
    result_dict = {"ruin_rate": ruin_rate, "success_rate": success_rate, "avg_rounds": avg_rounds}
    return result_dict

def plot_simulations(simulation_results, goal):

    """
        Plots up to 20 sampled simulation paths. Returns a matplotlib figure.
    """

    k =  min(20, len(simulation_results))
    random_sample = random.sample(simulation_results, k)
    ruin_labeled = False
    success_labeled = False
    fig, ax = plt.subplots(figsize=(12, 6))
    for s in random_sample:
        if s[-1] == 0:
            if ruin_labeled == False:
                ax.plot(s, color='red', label = "lose")
                ruin_labeled = True
            else:
                ax.plot(s, color='red')
        if s[-1] >= goal:
            if success_labeled == False:
                ax.plot(s, color='green', label = "win")
                success_labeled = True
            else:
                ax.plot(s, color='green')
    ax.axhline(y=goal, color='gold', linestyle='--')
    ax.axhline(y=0, color='black', linestyle='--')
    ax.set_title("Simulation results chart")
    ax.set_xlabel("Number of rounds")
    ax.set_ylabel("Capital")
    ax.legend()
    return fig

def calculate_kelly(p, b):

    """
    Calculates the optimal betting fraction using the Kelly Criterion formula. Returns a float.
    """

    return (p*b - (1-p))/b

def simulate_kelly(capital, p, b, n_rounds, fraction):

    """
        Simulates capital growth over n_rounds using a fixed betting fraction. Returns a list of capital values.
    """

    capital_history = [capital]
    for round in range(n_rounds):
        frac_capital = capital * fraction
        coin_toss = random.random()
        if coin_toss < p:
            capital += frac_capital*b
            capital_history.append(capital)
        else:
            capital -= frac_capital
            capital_history.append(capital)
    return capital_history

def plot_kelly(capital, p, b, n_rounds):

    """
        Plots capital growth for four Kelly strategies on a log scale. Returns a matplotlib figure.
    """

    fig, ax = plt.subplots(figsize=(12, 6))
    full_kelly = calculate_kelly(p, b)

    history_full = simulate_kelly(capital, p, b, n_rounds, full_kelly)
    history_half = simulate_kelly(capital, p, b, n_rounds, full_kelly / 2)
    history_double = simulate_kelly(capital, p, b, n_rounds, full_kelly * 2)
    history_fixed = simulate_kelly(capital, p, b, n_rounds, 0.1)

    ax.plot(history_full, color='green', label="Full Kelly")
    ax.plot(history_half, color='yellow', label="Half Kelly")
    ax.plot(history_double, color='red', label="Double Kelly")
    ax.plot(history_fixed, color='blue', label="Fixed 10%")
    ax.set_yscale('log')
    ax.legend()
    ax.set_title("Results of Kelly simulations for four strategies")
    ax.set_xlabel("Number of rounds")
    ax.set_ylabel("Capital")

    return fig

def analytical_ruin(capital, goal, p):

    """
        Calculates theoretical ruin probability using the Gambler's Ruin formula. Returns a float between 0 and 1.
    """

    if p == 0.5:
        ruin_p = 1- (capital / goal)
    else:
        ruin_p = (1 - (p / (1-p)) ** capital )/(1 - (p / (1-p)) ** goal)

    return ruin_p

tab1, tab2 = st.tabs(["Gambler's ruin", "Kelly Criterion"])

with tab1:
    st.title("Gambler's Ruin Simulator")
    st.write("App for gambler's ruin simulation and optimal money management ")
    st.info("This simulation models a gambler who starts with a set capital and aims to reach a goal. In each round, they win or lose 1 unit. Green paths reach the goal, red paths go bankrupt. Ruin Rate shows what percentage of simulations ended in bankruptcy.")
    capital = st.slider("Capital", min_value=10, max_value=500, value=100, key="gambler_capital", step = 10)
    st.caption("Starting capital available for betting")
    goal = st.slider("Goal", min_value=50, max_value=1000, value=200, key = "gambler_goal", step = 10)
    st.caption("The target capital you want to reach")
    n_simulations = st.slider("Number of simulations", min_value=10, max_value=1000, value=100, key = "gambler_simulations", step = 10)
    st.caption("More simulations = more accurate results, but slower computation")
    p = st.slider("Probability of winning", min_value=0.1, max_value=0.9, value=0.5,key = "gambler_probability")
    st.caption("p > 0.5 means you have an edge over the house")

    if st.button("Run simulation", key="run_gambler"):
        simulation = simulate_gambler(capital, goal, p, n_simulations)
        result = analyze_results(simulation)
        fig = plot_simulations(simulation, goal)
        ruin_formula = analytical_ruin(capital, goal, p)

        st.write("Result:")
        st.metric("Ruin Rate", round(result["ruin_rate"], 2))
        st.caption("Percentage of simulations ending in bankruptcy")
        st.metric("Success Rate", round(result["success_rate"], 2))
        st.caption("Percentage of simulations reaching the goal")
        st.metric("Average Rounds", round(result["avg_rounds"], 2))
        st.caption( "Average number of rounds per simulation")
        st.metric("Formula Analysis", round(ruin_formula * 100, 2))
        st.caption("Theoretical ruin probability from the Gambler's Ruin formula (p=0.5: 1-k/N, else: (1-(p/q)^k)/(1-(p/q)^N)). Compare with Ruin Rate above.")
        st.pyplot(fig)
        st.caption("Showing up to 20 randomly sampled paths.Each line represents one simulation. Green lines reached the goal, red lines went bankrupt. Notice how even with p=0.5, many paths end in ruin - this is the core insight of Gambler's Ruin.")

with tab2:

    st.title("Kelly Criterion Simulator")
    st.info("The Kelly Criterion calculates the optimal fraction of capital to bet in each round to maximize long-term growth. Full Kelly is the mathematical optimum, Half Kelly is more conservative. Double Kelly shows what happens when you overbet — even with an edge, you can go bankrupt. The chart uses a logarithmic scale.")
    capital = st.slider("Capital", min_value=10, max_value=500, value=100, key="kelly_capital", step = 10)
    p = st.slider("Probability of winning", min_value=0.1, max_value=0.9, value=0.5, key="kelly_probability")
    st.caption("Probability of winning per round. p > 0.5 means you have an edge over the house")
    b = st.slider("Odds (payout ratio)",min_value=0.1, max_value=5.0, value=1.0, key = "kelly_odds")
    st.caption("If b=2, you win 2 units for every 1 unit risked")
    n_rounds = st.slider("Number of rounds", min_value=10, max_value=1000, value=200, key = "kelly_rounds", step = 10)
    st.caption("How many trades/bets to simulate")

    if st.button("Run simulation", key="run_kelly"):
        f = calculate_kelly(p, b)
        fig = plot_kelly(capital, p, b, n_rounds)
        st.write("Result:")
        st.metric("Full Kelly", round(f, 2))
        if f == 0.0:
            st.warning("If f* = 0, the Kelly Criterion recommends not betting — you have no mathematical edge. Increase p above 0.5 or b above 1.0 to see optimal betting strategies.")
        st.pyplot(fig)
        st.caption("All four strategies start with the same capital and probability. Full Kelly grows fastest, but Double Kelly - despite having an edge - collapses to zero. This shows why overbetting is as dangerous as underbetting.")
