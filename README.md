<h1>Analysing a Coin Game: Probability and Strategies</h1>

<h2>Description</h2>
This project explores a probability-based coin game where two players toss a coin **n** times and try to match positions in each other’s sequences. At first, the game seems to always give a 50% chance of victory. Using combinatorics, conditional probability, and Python modelling, I investigated whether strategies can raise the win probability above 50%.

---

<h2>Languages and Utilities Used</h2>

- **Mathematics**: Probability, combinatorics, conditional probability  
- **Python**: itertools, Counter (strategy modelling)  

---

<h2>Methodology</h2>

1. Analysed primitive fixed strategies → always 50% probability.  
2. Applied conditional probability to design more complex strategies.  
3. Built a Python model (`code.py`) to simulate all player strategies, eliminate symmetrical cases, and compute probabilities.  

---

<h2>Findings</h2>

- **Primitive strategies:** 50% win rate.  
- **Complex strategies:** raised win probability to:  
  - 62.5% (n = 2)  
  - 68.75% (n = 3)  
  - ~69.5% (n = 4, mirrored strategies)  
- Probabilities appear to converge towards **70%** as n increases.  

---

<h2>Limitations</h2>

- Exponential growth of strategies makes exhaustive testing infeasible beyond n=3.  
- Some strategies are only valid theoretically (infinite tosses).  

---

