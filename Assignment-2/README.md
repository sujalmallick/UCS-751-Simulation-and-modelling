# UCS751: Modeling and Simulation — Assignment 2

- **Name:** Sujal Mallick
- **Roll Number:** 102303266

---

## Question 1: Simulation of an $(M, N)$ Periodic Review Inventory System

### (a) Complete 12-Day Simulation Table

Parameters:
- Maximum order-up-to level $M = 12$ units, review period $N = 4$ days (reviews at end of Day 4, Day 8, Day 12).
- Initial inventory at start of Day 1: $12$ units, no pending orders.
- Unmet demand is lost sales ($\text{Ending Inventory} = \max(0, \text{Beginning Inventory} - \text{Demand})$).
- Order placed at end of day $d$ with lead time $L$ arrives at beginning of day $d + L + 1$:
  - Day 4 ($L=1$) $\to$ arrives beginning of Day $4+1+1 = \mathbf{6}$.
  - Day 8 ($L=2$) $\to$ arrives beginning of Day $8+2+1 = \mathbf{11}$.
  - Day 12 ($L=0$) $\to$ arrives beginning of Day $12+0+1 = \mathbf{13}$ (outside the 12-day horizon).

| Day | Order Received | Beginning Inventory | Demand | Ending Inventory | Shortage (Lost Sales) | Order Placed (Qty, Lead Time $L$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 0 | 12 | 4 | 8 | 0 | — |
| 2 | 0 | 8 | 2 | 6 | 0 | — |
| 3 | 0 | 6 | 3 | 3 | 0 | — |
| **4** | 0 | 3 | 2 | 1 | 0 | **Qty = 11, $L = 1$** (arrives Day 6) |
| 5 | 0 | 1 | 3 | 0 | 2 | — |
| 6 | 11 | 11 | 4 | 7 | 0 | — |
| 7 | 0 | 7 | 1 | 6 | 0 | — |
| **8** | 0 | 6 | 2 | 4 | 0 | **Qty = 8, $L = 2$** (arrives Day 11) |
| 9 | 0 | 4 | 5 | 0 | 1 | — |
| 10 | 0 | 0 | 3 | 0 | 3 | — |
| 11 | 8 | 8 | 2 | 6 | 0 | — |
| **12** | 0 | 6 | 1 | 5 | 0 | **Qty = 7, $L = 0$** (arrives Day 13) |
| **Total** | **19** | — | **32** | **46** | **6** | **3 orders placed** |

---

### (b) Performance Metrics & 12-Day Inventory Cost

1. **Average Ending Inventory per Day:**
   $$\text{Average Ending Inventory} = \frac{\sum_{d=1}^{12} \text{Ending Inventory}_d}{12} = \frac{46}{12} \approx \mathbf{3.8333 \text{ units/day}}$$

2. **Service Level (Proportion of Total Demand Satisfied):**
   $$\text{Total Demand} = 32 \text{ units}, \quad \text{Total Lost Sales} = 6 \text{ units}, \quad \text{Demand Satisfied} = 32 - 6 = 26 \text{ units}$$
   $$\text{Service Level} = \frac{26}{32} = \mathbf{0.8125 \text{ (or } 81.25\%)}$$

3. **Total 12-Day Inventory Cost:**
   - **Ordering Cost:** $3 \text{ orders} \times \text{₹}120 = \text{₹}360$
   - **Holding Cost:** $46 \text{ unit-days} \times \text{₹}3 = \text{₹}138$
   - **Shortage Cost:** $6 \text{ units} \times \text{₹}25 = \text{₹}150$
   $$\text{Total Cost} = 360 + 138 + 150 = \mathbf{\text{₹}648}$$

---

### (c) Disadvantages vs. Inherent Limitations of Simulation

- **Disadvantages (practical/resource drawbacks that can often be mitigated):**
  - Model building and validation can be **time-consuming and expensive**.
  - Running large experiments requires **significant computational resources**.
  - Output analysis requires **statistical expertise** (handling warm-up, variance reduction, confidence intervals).
- **Inherent Limitations (fundamental methodological boundaries):**
  - Simulation is **descriptive, not prescriptive**: it evaluates *"what-if"* scenarios for given inputs rather than directly finding a mathematically guaranteed global optimum.
  - Results are **estimates subject to sampling variability**, never exact closed-form analytical solutions.
  - **Garbage-in, garbage-out:** the model cannot discover system behaviors or relationships that were omitted from its assumptions and input distributions.

---

## Question 2: Statistical Testing of Pseudo-Random Number Generators

Sequence ($N = 20$):
`0.32, 0.58, 0.74, 0.89, 0.45, 0.61, 0.23, 0.14, 0.67, 0.82, 0.91, 0.50, 0.38, 0.71, 0.85, 0.42, 0.19, 0.63, 0.77, 0.28`

### (a) Chi-Square Uniformity Test ($\alpha = 0.05$, $n = 4$ intervals)

- **Null Hypothesis ($H_0$):** The numbers are uniformly distributed on $[0, 1]$.
- **Alternative Hypothesis ($H_1$):** The numbers are not uniformly distributed on $[0, 1]$.
- Expected frequency per interval: $E_i = \frac{N}{n} = \frac{20}{4} = 5$.

| Sub-interval | Values in Interval | Observed ($O_i$) | Expected ($E_i$) | $\frac{(O_i - E_i)^2}{E_i}$ |
| :--- | :--- | :---: | :---: | :---: |
| $[0.00, 0.25)$ | `0.23, 0.14, 0.19` | 3 | 5 | $\frac{(3-5)^2}{5} = 0.80$ |
| $[0.25, 0.50)$ | `0.32, 0.45, 0.38, 0.42, 0.28` | 5 | 5 | $\frac{(5-5)^2}{5} = 0.00$ |
| $[0.50, 0.75)$ | `0.58, 0.74, 0.61, 0.67, 0.50, 0.71, 0.63` | 7 | 5 | $\frac{(7-5)^2}{5} = 0.80$ |
| $[0.75, 1.00]$ | `0.89, 0.82, 0.91, 0.85, 0.77` | 5 | 5 | $\frac{(5-5)^2}{5} = 0.00$ |
| **Total** | — | **20** | **20** | **$\chi_0^2 = 1.60$** |

- Critical value: $\chi^2(0.05, 3) = 7.815$.
- **Conclusion:** Since $\chi_0^2 = 1.60 < 7.815$, we **fail to reject $H_0$**. There is no evidence against uniformity at $\alpha = 0.05$.

---

### (b) Runs Up and Down Independence Test ($\alpha = 0.05$)

- **Null Hypothesis ($H_0$):** The sequence of numbers is independent.
- **Alternative Hypothesis ($H_1$):** The sequence is not independent.

Constructing signs for $X_{i+1} - X_i$ ($19$ signs):
$$+\ +\ +\ -\ +\ -\ -\ +\ +\ +\ -\ -\ +\ +\ -\ -\ +\ +\ -$$
Grouping into runs of identical signs:
`(+++)` `(-)` `(+)` `(--)` `(+++)` `(--)` `(++)` `(--)` `(++)` `(-)`

- Total number of runs: $a = \mathbf{10}$
- Expected runs under $H_0$:
  $$\mu_a = \frac{2N - 1}{3} = \frac{2(20) - 1}{3} = \frac{39}{3} = \mathbf{13}$$
- Variance and standard deviation under $H_0$:
  $$\sigma_a^2 = \frac{16N - 29}{90} = \frac{16(20) - 29}{90} = \frac{291}{90} \approx 3.2333 \implies \sigma_a \approx 1.7981$$
- Standardized test statistic:
  $$Z_0 = \frac{a - \mu_a}{\sigma_a} = \frac{10 - 13}{1.7981} \approx \mathbf{-1.6684}$$
- Critical value: $z(0.025) = 1.96$.

**Conclusion:** Since $|Z_0| = 1.6684 < 1.96$, we **fail to reject $H_0$** at $\alpha = 0.05$. There is no statistically significant evidence against independence.

---

### (c) Why Passing Both Tests Does Not Prove True Randomness & Mersenne Twister Advantage

1. **Why Failing to Reject $H_0$ Does Not Prove True Randomness:**
   - Statistical tests can only **fail to reject** $H_0$ (absence of evidence is not proof of randomness); a deterministic PRNG is by definition completely predictable given its seed and state.
   - Chi-Square and Runs Up-and-Down only check **low-order properties** (1D marginal distribution and pairwise sign transitions). A generator can pass both while still having **higher-dimensional lattice defects**, short period, or long-range correlations.
2. **Advantage of Mersenne Twister (MT19937) over Classical LCGs:**
   - MT19937 has an astronomically long period of **$2^{19937} - 1$** (vs. $2^{31}$ or $2^{32}$ for classical LCGs) and achieves **$623$-dimensional equidistribution**, eliminating the low-dimensional hyperplane/lattice artifacts that plague LCGs.

---

## Question 3: Special and Transformation Methods for Non-Uniform Variates

Given stream: $U = \{0.25, 0.60, 0.45, 0.72, 0.90, 0.55\}$.

### (a) Box–Muller Normal Generation

Using $U(1) = 0.25$ and $U(2) = 0.60$:
$$Z_1 = \sqrt{-2\ln U(1)}\cos(2\pi U(2)) = \sqrt{-2\ln(0.25)}\cos(1.2\pi)$$
$$Z_2 = \sqrt{-2\ln U(1)}\sin(2\pi U(2)) = \sqrt{-2\ln(0.25)}\sin(1.2\pi)$$

Computing:
- $\sqrt{-2\ln(0.25)} = \sqrt{2.772589} \approx 1.665109$
- $\cos(1.2\pi) = \cos(216^\circ) \approx -0.809017 \implies Z_1 \approx \mathbf{-1.3471}$
- $\sin(1.2\pi) = \sin(216^\circ) \approx -0.587785 \implies Z_2 \approx \mathbf{-0.9787}$

Scaling to $N(\mu = 50, \sigma^2 = 64)$, where $\sigma = \sqrt{64} = 8$:
$$X_1 = 50 + 8 Z_1 = 50 + 8(-1.3471) \approx \mathbf{39.2232}$$
$$X_2 = 50 + 8 Z_2 = 50 + 8(-0.9787) \approx \mathbf{42.1702}$$

---

### (b) Poisson Variate Generation ($\alpha = 1.5$, $e^{-1.5} \approx 0.2231$)

Using the multiplicative algorithm starting from $U(3)$:
Initialize $n = 0$, $P = 1$. Multiply $P \leftarrow P \cdot U_{3+n}$ until $P < e^{-1.5} \approx 0.2231$:

1. $n = 0$: $P = 1 \times U(3) = 0.4500 \ge 0.2231 \implies$ increment $n = 1$
2. $n = 1$: $P = 0.4500 \times U(4) = 0.4500 \times 0.72 = 0.3240 \ge 0.2231 \implies$ increment $n = 2$
3. $n = 2$: $P = 0.3240 \times U(5) = 0.3240 \times 0.90 = 0.2916 \ge 0.2231 \implies$ increment $n = 3$
4. $n = 3$: $P = 0.2916 \times U(6) = 0.2916 \times 0.55 = 0.1604 < 0.2231 \implies$ **stop!**

Therefore, the generated Poisson variate is **$N = 3$ arrivals**.

---

### (c) Weibull Inverse Transform & Erlang-$k$ Single-Logarithm Convolution

1. **Weibull Inverse-Transform Formula:**
   Given $F(x) = 1 - \exp\left[-\left(\frac{x}{\alpha}\right)^\beta\right] = U$:
   $$\exp\left[-\left(\frac{x}{\alpha}\right)^\beta\right] = 1 - U \implies -\left(\frac{x}{\alpha}\right)^\beta = \ln(1 - U) \implies X = \alpha\left[-\ln(1 - U)\right]^{1/\beta}$$
   *(Equivalently, since $1-U \sim \text{Uniform}(0,1)$, $X = \alpha(-\ln U)^{1/\beta}$.)*

2. **Erlang-$k$ Variate Using a Single Logarithm:**
   An $\text{Erlang-}k(\lambda)$ random variable is the sum of $k$ independent $\text{Exp}(\lambda)$ phase times:
   $$X = \sum_{i=1}^{k} E_i = \sum_{i=1}^{k} \left(-\frac{1}{\lambda}\ln U_i\right)$$
   Using the logarithm product rule $\sum_{i=1}^{k}\ln U_i = \ln\left(\prod_{i=1}^{k} U_i\right)$, this collapses to a **single logarithm**:
   $$X = -\frac{1}{\lambda}\ln\left(\prod_{i=1}^{k} U_i\right)$$

---

## Question 4: Finite Automata, Petri Net Reachability, and Cellular Traffic Modeling

### (a) Finite Automata (Moore Machine) for Parking Ticket Machine

Ticket price = ₹20; coins accepted: $\Sigma = \{₹5, ₹10\}$.
In a Moore Machine $M = (Q, \Sigma, \delta, q_0, F, \Lambda)$, outputs depend solely on the current state:
- **States ($Q$):** $\{q_0, q_5, q_{10}, q_{15}, q_{20}, q_{25}\}$ representing cumulative balance inserted (₹0, ₹5, ₹10, ₹15, ₹20, ₹25).
- **Input Alphabet ($\Sigma$):** $\{5, 10\}$.
- **Initial State ($q_0$):** ₹0 inserted.
- **Accepting States ($F$):** $\{q_{20}, q_{25}\}$ (dispense pass; $q_{25}$ also returns ₹5 change).
- **Output ($\Lambda(q)$):** `(Pass?, Change Returned)`.

**State-Transition and Output Table:**

| Current State | Input = ₹5 | Input = ₹10 | Output (Pass Dispensed, Change) |
| :---: | :---: | :---: | :--- |
| $q_0$ (₹0) | $q_5$ | $q_{10}$ | `(No Pass, ₹0)` |
| $q_5$ (₹5) | $q_{10}$ | $q_{15}$ | `(No Pass, ₹0)` |
| $q_{10}$ (₹10) | $q_{15}$ | $q_{20}$ | `(No Pass, ₹0)` |
| $q_{15}$ (₹15) | $q_{20}$ | $q_{25}$ | `(No Pass, ₹0)` |
| **$q_{20}$ (₹20)** | $q_5$ *(next txn)* | $q_{10}$ *(next txn)* | **`(Dispense Pass, ₹0)`** |
| **$q_{25}$ (₹25)** | $q_5$ *(next txn)* | $q_{10}$ *(next txn)* | **`(Dispense Pass, ₹5 change)`** |

---

### (b) Petri Net Behavioural Properties & Concurrency vs. Conflict

1. **$k$-Boundedness and Safeness:**
   - A Petri net is **$k$-bounded** if, for every reachable marking $M \in R(M_0)$ and every place $p \in P$, the number of tokens never exceeds $k$: $M(p) \le k$.
   - A Petri net is **safe** if it is **$1$-bounded** ($M(p) \le 1$ for all $p \in P$ and all reachable $M$).
2. **Liveness:**
   - A transition $t$ is **live** if, from every reachable marking $M \in R(M_0)$, there exists a firing sequence that eventually enables and fires $t$ again (no part of the system permanently starves). A Petri net is live if all its transitions are live.
3. **Deadlock:**
   - A **deadlock** is a reachable marking $M \in R(M_0)$ in which **no transition is enabled**, halting all further execution of the net.
4. **Concurrency vs. Conflict:**
   - **Concurrency:** Two enabled transitions $t_1, t_2$ are concurrent if they have **disjoint input places** (or sufficient tokens to satisfy both simultaneously), so firing one does **not** disable the other—they can fire in either order or simultaneously.
   - **Conflict:** Two enabled transitions $t_1, t_2$ are in conflict if they **share at least one input place** with insufficient tokens for both, so firing one **disables** the other (e.g., two processes competing for a single mutex token).

---

### (c) Nagel–Schreckenberg Traffic Cellular Automaton

Parameters: $L = 12$ cells ($0$ to $11$, periodic), $v_{\max} = 4$, $p = 0.25$.
Initial state at $t$:
- Vehicle 1: cell $x_1 = 1$, speed $v_1 = 3$
- Vehicle 2: cell $x_2 = 5$, speed $v_2 = 2$
- Vehicle 3: cell $x_3 = 9$, speed $v_3 = 4$

**Step 1 — Acceleration ($v_i \leftarrow \min(v_i + 1, v_{\max})$):**
- $v_1 = \min(3 + 1, 4) = 4$
- $v_2 = \min(2 + 1, 4) = 3$
- $v_3 = \min(4 + 1, 4) = 4$

**Step 2 — Braking ($v_i \leftarrow \min(v_i, d_i)$, where $d_i = \text{empty cells ahead}$):**
- Gap ahead of Vehicle 1 (cells 2, 3, 4): $d_1 = (5 - 1 - 1) = 3 \implies v_1 = \min(4, 3) = 3$
- Gap ahead of Vehicle 2 (cells 6, 7, 8): $d_2 = (9 - 5 - 1) = 3 \implies v_2 = \min(3, 3) = 3$
- Gap ahead of Vehicle 3 (cells 10, 11, 0): $d_3 = (1 - 9 - 1) \bmod 12 = 3 \implies v_3 = \min(4, 3) = 3$

**Step 3 — Randomisation (only Vehicle 2 dawdles: $v_2 \leftarrow \max(v_2 - 1, 0)$):**
- $v_1 = 3$
- $v_2 = 3 - 1 = 2$
- $v_3 = 3$

**Step 4 — Motion ($x_i(t+1) = (x_i(t) + v_i) \bmod 12$):**
- Vehicle 1: $(1 + 3) \bmod 12 = \mathbf{4}$ (speed $3$)
- Vehicle 2: $(5 + 2) \bmod 12 = \mathbf{7}$ (speed $2$)
- Vehicle 3: $(9 + 3) \bmod 12 = \mathbf{0}$ (speed $3$)

**Why Randomisation Is Essential for Phantom Traffic Jams:**
Without randomisation, vehicles in a uniform flow would accelerate smoothly to a deterministic equilibrium speed and never spontaneously slow down. The randomisation (dawdling) step introduces realistic **driver speed fluctuations / over-braking**. At sufficient traffic density, a single random deceleration forces trailing vehicles to brake harder, triggering a **backward-propagating shockwave**—a **phantom traffic jam** that forms spontaneously with no physical bottleneck or accident.

---

## Question 5: Batch Means Analysis, Variance Reduction, and Simulator V&V

### (a) Batch Means Confidence Interval ($k = 8$, $t(7, 0.975) = 2.365$)

Batch means: $\{3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1\}$

1. **Grand Mean ($\bar{\bar{X}}$):**
   $$\bar{\bar{X}} = \frac{3.1 + 2.7 + 3.4 + 2.9 + 3.6 + 2.8 + 3.2 + 3.1}{8} = \frac{24.8}{8} = \mathbf{3.1000 \text{ minutes}}$$

2. **Sample Variance ($s^2$) and Standard Deviation ($s$):**
   Deviations $(X_j - 3.1)$: $0.0, -0.4, +0.3, -0.2, +0.5, -0.3, +0.1, 0.0$
   $$\sum_{j=1}^{8} (X_j - \bar{\bar{X}})^2 = 0 + 0.16 + 0.09 + 0.04 + 0.25 + 0.09 + 0.01 + 0 = 0.64$$
   $$s^2 = \frac{0.64}{8 - 1} = \frac{0.64}{7} \approx 0.091429 \implies s = \sqrt{0.091429} \approx \mathbf{0.3024}$$

3. **95% Confidence Interval:**
   $$\text{Half-width} = t(7, 0.975) \cdot \frac{s}{\sqrt{k}} = 2.365 \times \frac{0.3024}{\sqrt{8}} \approx \mathbf{0.2528}$$
   $$\text{CI}_{95\%} = 3.1000 \pm 0.2528 = \mathbf{[2.8472,\; 3.3528] \text{ minutes}}$$

---

### (b) Antithetic Variates (AV) Variance Proof

Let $(X^{(1)}, X^{(2)})$ be a pair of antithetic runs with $\text{Var}(X^{(1)}) = \text{Var}(X^{(2)}) = \sigma^2$ and $\rho = \text{Corr}(X^{(1)}, X^{(2)}) = \frac{\text{Cov}(X^{(1)}, X^{(2)})}{\sigma^2}$.

Using $\text{Var}(aA + bB) = a^2\text{Var}(A) + b^2\text{Var}(B) + 2ab\,\text{Cov}(A, B)$:
$$\text{Var}\!\left(\frac{X^{(1)} + X^{(2)}}{2}\right) = \frac{1}{4}\left[\text{Var}(X^{(1)}) + \text{Var}(X^{(2)}) + 2\,\text{Cov}(X^{(1)}, X^{(2)})\right]$$
Substitute $\text{Var}(X^{(1)}) = \text{Var}(X^{(2)}) = \sigma^2$ and $\text{Cov}(X^{(1)}, X^{(2)}) = \rho\sigma^2$:
$$\text{Var}\!\left(\frac{X^{(1)} + X^{(2)}}{2}\right) = \frac{1}{4}\left[\sigma^2 + \sigma^2 + 2\rho\sigma^2\right] = \frac{2\sigma^2(1 + \rho)}{4} = \mathbf{\frac{\sigma^2}{2}(1 + \rho)}$$

**Condition for Guaranteed Variance Reduction:**
Since independent runs have variance $\sigma^2 / 2$, AV reduces variance whenever $\rho < 0$ (negative correlation). This is mathematically guaranteed when the simulation response function $h(U_1, U_2, \dots)$ is **monotonic** (monotonically non-decreasing or monotonically non-increasing) in each uniform random input $U_i$ (e.g., via inverse-transform sampling), because replacing $U_i$ with $1 - U_i$ reverses the direction of $h$ and forces $\text{Cov}(X^{(1)}, X^{(2)}) \le 0$.

---

### (c) Verification vs. Validation

- **Verification:** *"Are we building the model right?"* — Checking that the computer program / simulator accurately implements the conceptual model and specifications without bugs.
  - **Techniques:**
    1. **Structured Walkthrough / Code Review & Unit Testing** of event handlers and random variate generators.
    2. **Event Trace / Step-by-Step Debugging** (comparing a small hand-simulated trace against simulator output) and **Degenerate/Boundary Case Testing** (e.g., setting service times to constants or arrival rate to 0).
- **Validation:** *"Are we building the right model?"* — Checking that the simulator is an accurate representation of the real-world system for its intended purpose.
  - **Techniques:**
    1. **Comparison with Historical / Real-World System Data** (using statistical hypothesis tests or confidence intervals on KPIs like throughput and waiting time).
    2. **Face Validity & Sensitivity Analysis** (having domain experts inspect model behavior and checking that output changes in the expected direction when key parameters like arrival rate vary).
