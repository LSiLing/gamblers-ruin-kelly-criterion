# Gambler's Ruin & Kelly Criterion Simulator

An interactive web application built with Streamlit that demonstrates two fundamental concepts in probability theory and risk management — Gambler's Ruin and the Kelly Criterion.

This is part of my self-directed learning journey in Python and data science.

---

## What this project does

- Simulates thousands of gambler paths using Monte Carlo methods, tracking capital over time
- Calculates ruin rate, success rate, and average number of rounds across all simulations
- Verifies simulation results against the analytical Gambler's Ruin formula
- Calculates the optimal betting fraction using the Kelly Criterion formula
- Compares four betting strategies: Full Kelly, Half Kelly, Double Kelly, and Fixed 10%
- Visualizes all results interactively — users can adjust parameters with sliders and run new simulations instantly

---

## Key concepts

**Gambler's Ruin** models what happens when a player with limited capital repeatedly bets against an opponent with unlimited capital. Even at p=0.5, ruin is mathematically inevitable in the long run. The analytical formula:
- p = 0.5: P(ruin) = 1 − k/N
- p ≠ 0.5: P(ruin) = (1 − (p/q)^k) / (1 − (p/q)^N)

**Kelly Criterion** answers a different question: given a real edge, how much should you bet per round to maximize long-term growth without risking ruin? Formula:
- f* = (bp − q) / b

where p = win probability, q = 1−p, b = payout ratio. If f* = 0, you have no mathematical edge and Kelly recommends not betting.

---

## Key findings from the simulator

- At p=0.5, capital=100, goal=200 the simulation returns ~50% ruin rate — matching the formula
- Increasing the number of simulations brings the result closer to the theoretical value each time
- Double Kelly leads to bankruptcy even when the player has a real edge — overbetting is as dangerous as having no edge at all
- Half Kelly grows slower but much more steadily than Full Kelly

---

## Technologies used

- Python 3.13
- Streamlit
- Matplotlib

---

## How to run

1. Clone the repository
2. Install dependencies:
```
pip install -r requirements.txt
```
3. Run the app:
```
streamlit run app.py
```

---

## What I learned

This project helped me connect probability theory with code in a hands-on way. By combining Monte Carlo simulations with analytical formulas, I could actually see mathematical concepts I had been studying come to life visually. Running the same simulation with 100 vs 1000 paths made the idea of statistical convergence feel real rather than abstract. The Kelly Criterion part was a good reminder that having an edge is not enough — how much you bet matters just as much.