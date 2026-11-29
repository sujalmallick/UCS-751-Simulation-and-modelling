# UCS751: Simulation & Modelling — Assignment 2

- **Name:** Sujal Mallick
- **Roll Number:** 102303266

---

## Q1. $(M, N)$ Periodic Review Inventory System

### (a) 12-Day Simulation Table
Here $M = 12$ units and $N = 4$ days, so we review inventory at the end of Days 4, 8, and 12. Day 1 starts with 12 units and no pending orders, and unmet demand becomes lost sales. An order placed at the end of day $d$ with lead time $L$ arrives at the start of day $d + L + 1$: Day 4 ($L=1$) arrives on Day 6, Day 8 ($L=2$) arrives on Day 11, and Day 12 ($L=0$) arrives on Day 13.

| Day | Order Rec. | Beg. Inv. | Demand | End Inv. | Shortage | Order Placed (Qty, $L$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 0 | 12 | 4 | 8 | 0 | — |
| 2 | 0 | 8 | 2 | 6 | 0 | — |
| 3 | 0 | 6 | 3 | 3 | 0 | — |
| **4** | 0 | 3 | 2 | 1 | 0 | **Qty = 11, $L = 1$** (Day 6) |
| 5 | 0 | 1 | 3 | 0 | 2 | — |
| 6 | 11 | 11 | 4 | 7 | 0 | — |
| 7 | 0 | 7 | 1 | 6 | 0 | — |
| **8** | 0 | 6 | 2 | 4 | 0 | **Qty = 8, $L = 2$** (Day 11) |
| 9 | 0 | 4 | 5 | 0 | 1 | — |
| 10 | 0 | 0 | 3 | 0 | 3 | — |
| 11 | 8 | 8 | 2 | 6 | 0 | — |
| **12** | 0 | 6 | 1 | 5 | 0 | **Qty = 7, $L = 0$** (Day 13) |
| **Total** | **19** | — | **32** | **46** | **6** | **3 orders** |

### (b) Performance Metrics and 12-Day Cost
From the totals in the table:
- **Average ending inventory per day:** $\frac{46}{12} \approx \mathbf{3.8333\text{ units/day}}$.
- **Service level:** Total demand is 32 and lost sales are 6, so 26 units are met. That gives $\frac{26}{32} = \mathbf{0.8125}$ ($81.25\%$).
- **Total 12-day cost:** Ordering cost is $3 \times \text{Rs.\,}120 = \text{Rs.\,}360$, holding cost is $46 \times \text{Rs.\,}3 = \text{Rs.\,}138$, and shortage cost is $6 \times \text{Rs.\,}25 = \text{Rs.\,}150$. Adding them gives $360 + 138 + 150 = \mathbf{\text{Rs.\,}648}$.

### (c) Disadvantages vs. Inherent Limitations
Disadvantages are practical issues like model-building cost, run time, and needing statistical skills to read outputs. Inherent limitations are built into the method itself: simulation only tests given "what-if" scenarios instead of finding a guaranteed optimum, gives noisy estimates rather than exact formulas, and cannot show behaviors left out of its input assumptions.

---

## Q2. Statistical Testing of PRNGs

Sequence ($N = 20$): `0.32, 0.58, 0.74, 0.89, 0.45, 0.61, 0.23, 0.14, 0.67, 0.82, 0.91, 0.50, 0.38, 0.71, 0.85, 0.42, 0.19, 0.63, 0.77, 0.28`.

### (a) Chi-Square Uniformity Test ($\alpha = 0.05$, $n = 4$)
Here $H_0$ is that the numbers follow $\text{Uniform}(0,1)$, and $H_1$ is that they do not. Each bin has expected count $E_i = 20/4 = 5$.

| Sub-interval | Observed ($O_i$) | Expected ($E_i$) | $(O_i - E_i)^2 / E_i$ |
| :--- | :---: | :---: | :---: |
| $[0.00, 0.25)$ | 3 | 5 | 0.80 |
| $[0.25, 0.50)$ | 5 | 5 | 0.00 |
| $[0.50, 0.75)$ | 7 | 5 | 0.80 |
| $[0.75, 1.00]$ | 5 | 5 | 0.00 |
| **Total** | **20** | **20** | **$\chi_0^2 = 1.60$** |

Since $\chi_0^2 = 1.60 < \chi^2(0.05, 3) = 7.815$, we **fail to reject $H_0$**.

### (b) Runs Up and Down Test ($\alpha = 0.05$)
Under $H_0$, the sequence is independent. Comparing each number to the previous one gives 19 signs:
`+ + + - + - - + + + - - + + - - + + -`

Counting the sign blocks gives $a = \mathbf{10}$ runs. Now we compute the mean and variance under $H_0$:
$$\mu_a = \frac{2N - 1}{3} = \frac{39}{3} = 13, \qquad \sigma_a^2 = \frac{16N - 29}{90} = \frac{291}{90} \approx 3.2333 \implies \sigma_a \approx 1.7981$$
$$Z_0 = \frac{a - \mu_a}{\sigma_a} = \frac{10 - 13}{1.7981} \approx \mathbf{-1.6684}$$
Because $|Z_0| = 1.6684 < z(0.025) = 1.96$, we **fail to reject $H_0$**.

### (c) Why Passing Both Tests Does Not Prove Randomness
Failing to reject $H_0$ only means these two tests found no flaw; a deterministic PRNG is still predictable from its seed, and 1D/sign tests miss higher-dimensional lattice patterns. Compared to classical LCGs, Mersenne Twister (MT19937) has a huge period of $2^{19937} - 1$ and $623$-dimensional equidistribution, so it avoids those hyperplane defects.

---

## Q3. Non-Uniform Variate Methods

Given stream: $U = \{0.25, 0.60, 0.45, 0.72, 0.90, 0.55\}$.

### (a) Box–Muller Normal Generation
Plugging $U(1) = 0.25$ and $U(2) = 0.60$ into the Box–Muller formulas:
$$Z_1 = \sqrt{-2\ln(0.25)}\cos(2\pi \cdot 0.60) \approx \mathbf{-1.3471}, \qquad Z_2 = \sqrt{-2\ln(0.25)}\sin(2\pi \cdot 0.60) \approx \mathbf{-0.9787}$$
Scaling to $N(\mu = 50, \sigma^2 = 64)$ where $\sigma = 8$:
$$X_1 = 50 + 8(-1.3471) \approx \mathbf{39.2232}, \qquad X_2 = 50 + 8(-0.9787) \approx \mathbf{42.1702}$$

### (b) Poisson Variate ($\alpha = 1.5$, $e^{-1.5} \approx 0.2231$)
Starting from $U(3)$ with $P = 1$, we multiply uniforms until $P < 0.2231$:
- $n=0$: $P = 0.4500 \ge 0.2231 \implies n=1$
- $n=1$: $P = 0.4500 \times 0.72 = 0.3240 \ge 0.2231 \implies n=2$
- $n=2$: $P = 0.3240 \times 0.90 = 0.2916 \ge 0.2231 \implies n=3$
- $n=3$: $P = 0.2916 \times 0.55 = 0.1604 < 0.2231 \implies \text{stop.}$

So the generated Poisson variate is $\mathbf{N = 3\text{ arrivals}}$.

### (c) Weibull and Erlang-$k$ Methods
For Weibull, setting $F(x) = 1 - \exp[-(x/\alpha)^\beta] = U$ and solving for $x$ gives $\mathbf{X = \alpha[-\ln(1 - U)]^{1/\beta}}$.

For Erlang-$k$ with rate $\lambda$ per phase, summing $k$ independent $\text{Exp}(\lambda)$ variates gives $X = \sum_{i=1}^k \left(-\frac{1}{\lambda}\ln U_i\right) = \mathbf{-\frac{1}{\lambda}\ln\!\left(\prod_{i=1}^k U_i\right)}$, which only needs one logarithm.

---

## Q4. Finite Automata, Petri Nets, and Traffic CA

### (a) Moore Machine for Parking Ticket Machine
Here $M = (Q, \Sigma, \delta, q_0, F, \Lambda)$ with $Q = \{q_0, q_5, q_{10}, q_{15}, q_{20}, q_{25}\}$, $\Sigma = \{5, 10\}$, and $F = \{q_{20}, q_{25}\}$.

| Current State | Input = Rs. 5 | Input = Rs. 10 | Moore Output (Pass, Change) |
| :---: | :---: | :---: | :--- |
| $q_0$ (Rs. 0) | $q_5$ | $q_{10}$ | (No Pass, Rs. 0) |
| $q_5$ (Rs. 5) | $q_{10}$ | $q_{15}$ | (No Pass, Rs. 0) |
| $q_{10}$ (Rs. 10) | $q_{15}$ | $q_{20}$ | (No Pass, Rs. 0) |
| $q_{15}$ (Rs. 15) | $q_{20}$ | $q_{25}$ | (No Pass, Rs. 0) |
| $q_{20}$ (Rs. 20) | $q_5$ (next txn) | $q_{10}$ (next txn) | **(Dispense Pass, Rs. 0)** |
| $q_{25}$ (Rs. 25) | $q_5$ (next txn) | $q_{10}$ (next txn) | **(Dispense Pass, Rs. 5 change)** |

### (b) Petri Net Behavioural Properties
1. **$k$-Boundedness and Safeness:** A net is $k$-bounded if $M(p) \le k$ for every place $p$ in every reachable marking $M$. It is **safe** when $k = 1$.
2. **Liveness:** Every transition $t$ can always be fired again along some future path from any reachable marking $M$.
3. **Deadlock:** A reachable marking $M$ where no transition is enabled, so the net stops.
4. **Concurrency vs. Conflict:** Concurrent transitions use separate input places, so firing one leaves the other enabled. Conflicting transitions share an input place with too few tokens, so firing one disables the other.

### (c) Nagel–Schreckenberg Traffic CA
Given $L = 12$ cells ($0\dots 11$, periodic), $v_{\max} = 4$, and $p = 0.25$, the vehicles start at $(x_1, v_1) = (1, 3)$, $(x_2, v_2) = (5, 2)$, and $(x_3, v_3) = (9, 4)$:
1. **Acceleration:** $v = [4, 3, 4]$.
2. **Braking:** Each vehicle has gap $d = 3$ ahead, so $v = [\min(4,3), \min(3,3), \min(4,3)] = [3, 3, 3]$.
3. **Randomisation:** Only Vehicle 2 dawdles, giving $v = [3, 2, 3]$.
4. **Motion:** $x_{\text{next}} = [(1+3)\bmod 12,\; (5+2)\bmod 12,\; (9+3)\bmod 12] = \mathbf{[4, 7, 0]}$ with speeds $\mathbf{[3, 2, 3]}$.

Without randomisation, vehicles settle into uniform spacing and never slow down on their own. The random dawdling step lets one driver dip in speed, forcing cars behind to brake harder and forming a backward-moving phantom jam with no bottleneck.

---

## Q5. Batch Means, Antithetic Variates, and V&V

### (a) Batch Means Confidence Interval
For the $k = 8$ batch means $\{3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1\}$:
$$\bar{\bar{X}} = \frac{24.8}{8} = \mathbf{3.1000}, \qquad s^2 = \frac{0.64}{7} \approx 0.091429 \implies s \approx \mathbf{0.3024}$$
Using $t(7, 0.975) = 2.365$:
$$\text{CI}_{95\%} = 3.1000 \pm 2.365 \cdot \frac{0.3024}{\sqrt{8}} = 3.1000 \pm 0.2528 = \mathbf{[2.8472,\; 3.3528]\text{ minutes}}$$

### (b) Antithetic Variates Variance Proof
Given $\text{Var}(X^{(1)}) = \text{Var}(X^{(2)}) = \sigma^2$ and $\text{Cov}(X^{(1)}, X^{(2)}) = \rho\sigma^2$:
$$\text{Var}\!\left(\frac{X^{(1)} + X^{(2)}}{2}\right) = \frac{1}{4}\left[\text{Var}(X^{(1)}) + \text{Var}(X^{(2)}) + 2\text{Cov}(X^{(1)}, X^{(2)})\right] = \frac{\sigma^2 + \sigma^2 + 2\rho\sigma^2}{4} = \mathbf{\frac{\sigma^2}{2}(1 + \rho)}$$
AV guarantees variance reduction ($\rho \le 0$) whenever the simulation response function is **monotonic** in each uniform input $U_i$.

### (c) Verification vs. Validation
Verification checks whether our code implements the model right, using techniques like unit tests/code walkthroughs and comparing event traces against hand calculations. Validation checks whether the model represents the real system right, using statistical tests against historical data and face validity/sensitivity checks.
