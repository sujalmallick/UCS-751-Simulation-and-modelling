# UCS751: Modeling and Simulation — Assignment 1

- **Name:** Sujal Mallick
- **Roll Number:** 102303266

---

## Question 1: Discrete-Event Simulation of a Single-Server Queuing System

### (a) Hand-Simulation Table (FIFO, Single Server)

Given: Customer 1 arrives at $t = 0$.
Formulas:
- $\text{Arrival Time}_i = \text{Arrival Time}_{i-1} + \text{IAT}_i$ (with $\text{Arrival Time}_1 = 0$)
- $\text{Service Start Time}_i = \max(\text{Arrival Time}_i, \text{Service End Time}_{i-1})$
- $\text{Service End Time}_i = \text{Service Start Time}_i + \text{Service Time}_i$
- $\text{Waiting Time in Queue}_i = \text{Service Start Time}_i - \text{Arrival Time}_i$
- $\text{Time in System}_i = \text{Service End Time}_i - \text{Arrival Time}_i$
- $\text{Server Idle Time}_i = \max(0, \text{Arrival Time}_i - \text{Service End Time}_{i-1})$

| Customer | Inter-arrival Time (min) | Arrival Time (min) | Service Time (min) | Service Start Time (min) | Service End Time (min) | Waiting Time in Queue (min) | Time in System (min) | Server Idle Time (min) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | — | 0 | 4 | 0 | 4 | 0 | 4 | 0 |
| 2 | 3 | 3 | 5 | 4 | 9 | 1 | 6 | 0 |
| 3 | 2 | 5 | 3 | 9 | 12 | 4 | 7 | 0 |
| 4 | 5 | 10 | 2 | 12 | 14 | 2 | 4 | 0 |
| 5 | 1 | 11 | 6 | 14 | 20 | 3 | 9 | 0 |
| 6 | 4 | 15 | 3 | 20 | 23 | 5 | 8 | 0 |
| 7 | 6 | 21 | 4 | 23 | 27 | 2 | 6 | 0 |
| 8 | 2 | 23 | 3 | 27 | 30 | 4 | 7 | 0 |
| **Total** | **23** | — | **30** | — | **30** | **21** | **51** | **0** |

---

### (b) Performance Metrics

1. **Average Waiting Time in Queue ($W_q$):**
   $$W_q = \frac{\sum_{i=1}^{8} \text{Waiting Time}_i}{8} = \frac{0 + 1 + 4 + 2 + 3 + 5 + 2 + 4}{8} = \frac{21}{8} = 2.625 \text{ minutes}$$

2. **Probability that an Arriving Customer Has to Wait ($P(\text{Wait})$):**
   Customers 2, 3, 4, 5, 6, 7, and 8 experience non-zero waiting time (7 out of 8 customers):
   $$P(\text{Wait}) = \frac{7}{8} = 0.875 \text{ (or } 87.5\%)$$

3. **Average Time Spent in the System ($W$):**
   $$W = \frac{\sum_{i=1}^{8} \text{Time in System}_i}{8} = \frac{4 + 6 + 7 + 4 + 9 + 8 + 6 + 7}{8} = \frac{51}{8} = 6.375 \text{ minutes}$$

4. **Server Utilisation ($\rho$):**
   $$\rho = \frac{\text{Total Busy Time}}{\text{Total Simulation Time}} = \frac{30}{30} = 1.00 \text{ (or } 100\%)$$
   *(The server never becomes idle during the 30-minute simulation window.)*

---

### (c) Why Mean Queue Length Must Be Time-Weighted

In a discrete-event simulator, queue length $L_q(t)$ is a continuous-time step function that changes only at discrete event epochs (arrivals and service starts), while remaining constant between events.
- **Simple event average** $\frac{1}{K}\sum_{k=1}^{K} L_q(t_k)$ weights each observed queue length equally regardless of how long that state persisted. For example, if the queue is empty for 50 minutes and briefly holds 3 customers for 1 minute each, an event average over-represents the brief bursts and distorts the true congestion level.
- **Time-weighted average** $\bar{L}_q = \frac{1}{T}\int_{0}^{T} L_q(t)\,dt = \frac{1}{T}\sum_k L_q(t_k)\Delta t_k$ weights each queue length by the duration $\Delta t_k$ it is held. This matches the physical expectation of queue length at a random point in time and satisfies **Little's Law** ($\bar{L}_q = \lambda W_q$).

---

## Question 2: Linear Congruential Generators (LCG) and Statistical Testing

Given: $X_{n+1} = (9 X_n + 5) \bmod 16$, with $a = 9$, $c = 5$, $m = 16$, and $X_0 = 3$.

### (a) Hull–Dobell Theorem Verification

An LCG achieves a full period of $m$ if and only if all three Hull–Dobell conditions hold:
1. **$\gcd(c, m) = 1$:**
   $\gcd(5, 16) = 1$. Since 5 is prime and does not divide 16, $c$ and $m$ are coprime. **(Condition 1 satisfied)**
2. **$a - 1$ is divisible by every prime factor of $m$:**
   The prime factorization of $m = 16$ is $2^4$, so its only prime factor is $p = 2$.
   Here, $a - 1 = 9 - 1 = 8$, and $2 \mid 8$. **(Condition 2 satisfied)**
3. **If $4 \mid m$, then $4 \mid (a - 1)$:**
   Since $4 \mid 16$, we check whether $4 \mid 8$. Indeed, $8 / 4 = 2$. **(Condition 3 satisfied)**

**Conclusion:** All three Hull–Dobell conditions hold, so the generator achieves the **full period of $m = 16$**.

---

### (b) First 8 Uniform Random Numbers

Using $X_{n+1} = (9X_n + 5) \bmod 16$ and $R(n) = X(n) / 16$:

| $n$ | Calculation | $X(n)$ | $R(n) = X(n)/16$ |
| :---: | :--- | :---: | :---: |
| 1 | $(9 \times 3 + 5) \bmod 16 = 32 \bmod 16$ | 0 | **0.0000** |
| 2 | $(9 \times 0 + 5) \bmod 16 = 5 \bmod 16$ | 5 | **0.3125** |
| 3 | $(9 \times 5 + 5) \bmod 16 = 50 \bmod 16$ | 2 | **0.1250** |
| 4 | $(9 \times 2 + 5) \bmod 16 = 23 \bmod 16$ | 7 | **0.4375** |
| 5 | $(9 \times 7 + 5) \bmod 16 = 68 \bmod 16$ | 4 | **0.2500** |
| 6 | $(9 \times 4 + 5) \bmod 16 = 41 \bmod 16$ | 9 | **0.5625** |
| 7 | $(9 \times 9 + 5) \bmod 16 = 86 \bmod 16$ | 6 | **0.3750** |
| 8 | $(9 \times 6 + 5) \bmod 16 = 59 \bmod 16$ | 11 | **0.6875** |

---

### (c) Kolmogorov–Smirnov (KS) Uniformity Test ($\alpha = 0.05$, $N = 5$)

- **Null Hypothesis ($H_0$):** The sample $\{R(1), \dots, R(5)\}$ is drawn from a $\text{Uniform}(0, 1)$ distribution.
- **Alternative Hypothesis ($H_1$):** The sample is not drawn from a $\text{Uniform}(0, 1)$ distribution.

Sort $R(1)$ through $R(5)$ in ascending order:
$$R_{(1)} = 0.0000,\quad R_{(2)} = 0.1250,\quad R_{(3)} = 0.2500,\quad R_{(4)} = 0.3125,\quad R_{(5)} = 0.4375$$

Compute $D^+ = \max_{1 \le i \le N}\left(\frac{i}{N} - R_{(i)}\right)$ and $D^- = \max_{1 \le i \le N}\left(R_{(i)} - \frac{i-1}{N}\right)$:

| $i$ | $R_{(i)}$ | $\frac{i}{N}$ | $\frac{i-1}{N}$ | $D_i^+ = \frac{i}{N} - R_{(i)}$ | $D_i^- = R_{(i)} - \frac{i-1}{N}$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 0.0000 | 0.20 | 0.00 | 0.2000 | 0.0000 |
| 2 | 0.1250 | 0.40 | 0.20 | 0.2750 | -0.0750 |
| 3 | 0.2500 | 0.60 | 0.40 | 0.3500 | -0.1500 |
| 4 | 0.3125 | 0.80 | 0.60 | 0.4875 | -0.2875 |
| 5 | 0.4375 | 1.00 | 0.80 | **0.5625** | -0.3625 |

- $D^+ = 0.5625$, $D^- = 0.0000$
- Test statistic: $D = \max(D^+, D^-) = 0.5625$
- Critical value: $D(0.05, N=5) = 0.565$

**Conclusion:** Since $D = 0.5625 < 0.565$, we **fail to reject $H_0$** at $\alpha = 0.05$. At this small sample size ($N = 5$), there is insufficient statistical evidence to reject uniformity (even though all 5 values lie below 0.5).

---

### (d) Failure of 1D-Uniform Generators in Multi-Dimensional Simulations (IBM's RANDU)

One-dimensional uniformity tests (such as Chi-Square and KS) only examine the **marginal distribution** of individual numbers $R_i$, ignoring **serial correlation** and joint structure across consecutive tuples $(R_i, R_{i+1}, \dots, R_{i+k-1})$ in $k$-dimensional space. Because all LCGs generate points that lie on a finite lattice, poor multiplier choices cause those points to collapse onto a very small number of hyperplanes.

**Example — IBM's RANDU:**
Defined by $X_{n+1} = 65539 X_n \bmod 2^{31}$ (with $a = 2^{16} + 3$):
- Although RANDU passes standard 1D uniformity tests, consecutive triplets satisfy the linear relation:
  $$X_{n+2} - 6X_{n+1} + 9X_n \equiv 0 \pmod{2^{31}}$$
- Consequently, when consecutive triplets $(R_n, R_{n+1}, R_{n+2})$ are plotted in the 3D unit cube $[0,1]^3$, **all points fall on just 15 parallel 2D planes**, leaving huge empty voids in 3D space. Any Monte Carlo integration or multi-dimensional simulation using RANDU suffers severe structural bias.

---

## Question 3: Non-Uniform Random Variate Generation

Given stream: $U = \{0.20, 0.75, 0.40, 0.85, 0.15\}$.

### (a) Inverse Transform Method (Exponential, Mean = 5 min, $\lambda = 0.2\text{ min}^{-1}$)

**Derivation:**
The CDF of $\text{Exp}(\lambda)$ is:
$$F(x) = 1 - e^{-\lambda x}, \quad x \ge 0$$
Setting $F(X) = U$ where $U \sim \text{Uniform}(0, 1)$:
$$1 - e^{-\lambda X} = U \implies e^{-\lambda X} = 1 - U \implies X = -\frac{1}{\lambda}\ln(1 - U) = -5\ln(1 - U)$$

**Generated Inter-Arrival Times:**
- Using $U(1) = 0.20$:
  $$X_1 = -5 \ln(1 - 0.20) = -5 \ln(0.80) \approx \mathbf{1.1157 \text{ minutes}}$$
- Using $U(2) = 0.75$:
  $$X_2 = -5 \ln(1 - 0.75) = -5 \ln(0.25) \approx \mathbf{6.9315 \text{ minutes}}$$
- Using $U(3) = 0.40$:
  $$X_3 = -5 \ln(1 - 0.40) = -5 \ln(0.60) \approx \mathbf{2.5541 \text{ minutes}}$$

---

### (b) Composition Method

The resolution time distribution is a mixture:
$$F(x) = 0.65\,F_1(x) + 0.35\,F_2(x)$$
where:
- $F_1(x)$ is $\text{Uniform}[2, 6]$ (standard queries, $p_1 = 0.65$), inverse transform $X = 2 + 4U_2$
- $F_2(x)$ is $\text{Exp}(\text{mean} = 10)$ (complex issues, $p_2 = 0.35$), inverse transform $X = -10\ln(1 - U_2)$

Using $(U(4), U(5)) = (0.85, 0.15)$:
1. Use $U(4) = 0.85$ to select the component: since $0.85 > 0.65$, select **Component 2 (complex issue, Exponential with mean 10)**.
2. Use $U(5) = 0.15$ to generate from $F_2$:
   $$X = -10 \ln(1 - 0.15) = -10 \ln(0.85) \approx \mathbf{1.6252 \text{ minutes}}$$

---

### (c) Acceptance–Rejection Method

Target PDF: $f(x) = 3x^2$ on $[0, 1]$. Proposal PDF: $g(x) = 1$ on $[0, 1]$.

1. **Tightest Bounding Constant $c$:**
   $$c = \max_{x \in [0, 1]} \frac{f(x)}{g(x)} = \max_{x \in [0, 1]} 3x^2 = 3 \quad (\text{attained at } x = 1)$$

2. **Algorithm:**
   - **Step 1:** Generate $U_1 \sim \text{Uniform}(0, 1)$ and set candidate $X = U_1$ (since $g(x) = 1$).
   - **Step 2:** Generate $U_2 \sim \text{Uniform}(0, 1)$ independently.
   - **Step 3:** If $U_2 \le \frac{f(X)}{c\,g(X)} = \frac{3X^2}{3 \cdot 1} = X^2$, **accept** and return $X$; otherwise **reject** and return to Step 1.

3. **Expected Number of Uniform Random Numbers per Accepted Variate:**
   - Acceptance probability per trial is $p_{\text{acc}} = \frac{1}{c} = \frac{1}{3}$.
   - Number of trials follows a Geometric distribution with mean $c = 3$.
   - Each trial consumes **2** uniform random numbers ($U_1$ and $U_2$).
   - Therefore, expected uniform random numbers per accepted variate $= 2 \times c = 2 \times 3 = \mathbf{6}$.

---

## Question 4: Parallel Process Modeling: Petri Nets and Cellular Automata

### (a) Petri Nets & Mutual Exclusion

Consider Process A and Process B competing for a single shared resource controlled by a mutex place.

**Formal 5-Tuple Definition $PN = (P, T, F, W, M_0)$:**
- **Places ($P$):** $\{p_{A,\text{idle}},\, p_{A,\text{crit}},\, p_{B,\text{idle}},\, p_{B,\text{crit}},\, p_{\text{mutex}}\}$
  - $p_{A,\text{idle}}, p_{B,\text{idle}}$: Processes A and B in their non-critical (idle/local) states
  - $p_{A,\text{crit}}, p_{B,\text{crit}}$: Processes A and B inside their critical sections
  - $p_{\text{mutex}}$: Shared resource / mutex lock
- **Transitions ($T$):** $\{t_{A,\text{enter}},\, t_{A,\text{exit}},\, t_{B,\text{enter}},\, t_{B,\text{exit}}\}$
- **Flow Relation ($F \subseteq (P \times T) \cup (T \times P)$):**
  $$F = \{(p_{A,\text{idle}}, t_{A,\text{enter}}), (p_{\text{mutex}}, t_{A,\text{enter}}), (t_{A,\text{enter}}, p_{A,\text{crit}}), (p_{A,\text{crit}}, t_{A,\text{exit}}), (t_{A,\text{exit}}, p_{A,\text{idle}}), (t_{A,\text{exit}}, p_{\text{mutex}}),$$
  $$\phantom{F = \{}(p_{B,\text{idle}}, t_{B,\text{enter}}), (p_{\text{mutex}}, t_{B,\text{enter}}), (t_{B,\text{enter}}, p_{B,\text{crit}}), (p_{B,\text{crit}}, t_{B,\text{exit}}), (t_{B,\text{exit}}, p_{B,\text{idle}}), (t_{B,\text{exit}}, p_{\text{mutex}})\}$$
- **Arc Weight Function ($W$):** $W(f) = 1$ for all $f \in F$.
- **Initial Marking ($M_0$):**
  $$M_0 = [M(p_{A,\text{idle}}),\, M(p_{A,\text{crit}}),\, M(p_{B,\text{idle}}),\, M(p_{B,\text{crit}}),\, M(p_{\text{mutex}})]^T = [1,\, 0,\, 1,\, 0,\, 1]^T$$

**Incidence Matrix $A$ ($|P| \times |T|$):**
Rows ordered as $(p_{A,\text{idle}}, p_{A,\text{crit}}, p_{B,\text{idle}}, p_{B,\text{crit}}, p_{\text{mutex}})$ and columns as $(t_{A,\text{enter}}, t_{A,\text{exit}}, t_{B,\text{enter}}, t_{B,\text{exit}})$:
$$A = \begin{pmatrix}
-1 &  1 &  0 &  0 \\
 1 & -1 &  0 &  0 \\
 0 &  0 & -1 &  1 \\
 0 &  0 &  1 & -1 \\
-1 &  1 & -1 &  1
\end{pmatrix}$$

**Place Invariant Proof of Mutual Exclusion:**
A place invariant (P-invariant) is a non-negative integer row vector $y^T$ satisfying $y^T A = 0$, which guarantees $y^T M = y^T M_0$ for every reachable marking $M$.
Choose:
$$y^T = [0,\, 1,\, 0,\, 1,\, 1]$$
Check $y^T A$:
- Column 1 ($t_{A,\text{enter}}$): $0(-1) + 1(1) + 0(0) + 1(0) + 1(-1) = 0$
- Column 2 ($t_{A,\text{exit}}$): $0(1) + 1(-1) + 0(0) + 1(0) + 1(1) = 0$
- Column 3 ($t_{B,\text{enter}}$): $0(0) + 1(0) + 0(-1) + 1(1) + 1(-1) = 0$
- Column 4 ($t_{B,\text{exit}}$): $0(0) + 1(0) + 0(1) + 1(-1) + 1(1) = 0$

Thus $y^T A = \mathbf{0}$, so for every reachable marking $M$:
$$M(p_{A,\text{crit}}) + M(p_{B,\text{crit}}) + M(p_{\text{mutex}}) = y^T M_0 = 0 + 0 + 1 = 1$$
Since token counts are non-negative integers ($M(p) \ge 0$), it is impossible to have $M(p_{A,\text{crit}}) \ge 1$ and $M(p_{B,\text{crit}}) \ge 1$ simultaneously. Hence **mutual exclusion is mathematically guaranteed**.

---

### (b) Why Petri Nets Scale Better Than DFAs (State-Space Explosion)

When modeling $n$ concurrent processes, each having $k$ local states:
- A **Deterministic Finite Automaton (DFA)** must explicitly represent the **Cartesian product** of all local states, requiring up to $k^n$ global states and an exponential number of transitions (exponential **state-space explosion**).
- A **Petri Net** models concurrency **structurally and locally**: each process only adds its own places and transitions, so the structural size of the net grows **linearly** ($O(n \cdot k)$) rather than exponentially ($O(k^n)$). Concurrency is captured implicitly by the distribution of tokens across places rather than enumerating every global interleaving.

---

### (c) 1-D Cellular Automaton — Wolfram's Rule 90

Rule: $s(i, t+1) = s(i-1, t) \oplus s(i+1, t)$ with periodic boundaries ($i-1 \bmod 9$, $i+1 \bmod 9$) on a 9-cell grid (indices $0$ to $8$).

- **$t = 0$:** `[0, 0, 0, 0, 1, 0, 0, 0, 0]`
- **$t = 1$:**
  - $i=3$: $s(2)\oplus s(4) = 0 \oplus 1 = 1$
  - $i=5$: $s(4)\oplus s(6) = 1 \oplus 0 = 1$
  - All other cells have both neighbors $0$, so they become $0$.
  - State: **`[0, 0, 0, 1, 0, 1, 0, 0, 0]`**
- **$t = 2$:**
  - $i=2$: $0 \oplus 1 = 1$
  - $i=4$: $1 \oplus 1 = 0$
  - $i=6$: $1 \oplus 0 = 1$
  - All other cells are $0$.
  - State: **`[0, 0, 1, 0, 0, 0, 1, 0, 0]`**
- **$t = 3$:**
  - $i=1$: $0 \oplus 1 = 1$
  - $i=3$: $1 \oplus 0 = 1$
  - $i=5$: $0 \oplus 1 = 1$
  - $i=7$: $1 \oplus 0 = 1$
  - All other cells are $0$.
  - State: **`[0, 1, 0, 1, 0, 1, 0, 1, 0]`**

**Why Synchronous Updates Require Double-Buffering:**
In a synchronous cellular automaton, every cell's state at $t+1$ must be computed purely from the states of its neighbors at time $t$. If updates were written **in-place** into a single array (e.g., updating left-to-right), then cell $i$ would read the *already-updated* $t+1$ value of cell $i-1$ and the *old* $t$ value of cell $i+1$, causing race/order-dependent corruption (asymmetric/Gauss–Seidel-like updates instead of true synchronous updates). Using two arrays (**double-buffering**: reading from `current` and writing to `next`, then swapping) preserves exact simultaneous state transitions.

---

## Question 5: Simulation Experiment Design, PERT Analysis, and Variance Reduction

### (a) Run-Length & Precision

Given: Pilot $n_0 = 40$, $\bar{X} = \text{₹}3{,}450$, $s = \text{₹}620$, $z_{0.975} = 1.96$, desired half-width $E = \text{₹}80$ at 95% confidence.

Using the normal approximation formula:
$$n = \left\lceil \left(\frac{z_{0.975} \cdot s}{E}\right)^2 \right\rceil = \left\lceil \left(\frac{1.96 \times 620}{80}\right)^2 \right\rceil = \left\lceil (15.19)^2 \right\rceil = \lceil 230.7361 \rceil = \mathbf{231 \text{ runs}}$$

**The Square-Root Law:**
The confidence interval half-width satisfies $E \propto \frac{1}{\sqrt{n}}$ (equivalently, $n \propto \frac{1}{E^2}$). Consequently, to **halve** the estimation error $E$ (double the precision), one must **quadruple ($4\times$)** the number of simulation replications.

---

### (b) Terminating vs. Steady-State Simulations & Initialization Bias

- **Terminating Simulation:** Has a natural, well-defined starting condition and stopping event/time (e.g., a bank operating from 9:00 AM to 5:00 PM, or a project network until completion). Performance metrics depend on the initial state and finite horizon.
- **Steady-State Simulation:** Models a system that runs indefinitely (or over a very long horizon where initial conditions should not matter), aiming to estimate long-run equilibrium parameters $\lim_{t \to \infty} E[Y(t)]$.

**Handling Initialization Bias:**
1. **Replication–Deletion Method:** Run $R$ independent replications, discard the initial warm-up period of length $l$ (where transient bias exists) from each replication, and average the remaining steady-state observations across the $R$ replications.
2. **Batch Means Method:** Run a **single** very long simulation, discard one warm-up period $l$ at the start, and divide the remaining output into $k$ contiguous, non-overlapping batches of length $m$. Each batch mean is treated as an approximately independent observation for confidence interval construction.

**Key Trade-off:**
Replication–Deletion guarantees statistical independence between replication averages, but **wastes $R \times l$ observations** across $R$ warm-up periods. Batch Means wastes only **one** warm-up period $l$, making it much more data-efficient, at the risk of **autocorrelation between adjacent batches** if batch size $m$ is too small.

---

### (c) PERT Merge-Event Bias & Common Random Numbers (CRN)

**Merge-Event Bias in Classical PERT:**
Classical PERT computes the expected project completion time by finding the critical path using **mean activity durations** and summing them: $E[\max(P_1, P_2, \dots, P_m)] \approx \max(E[P_1], E[P_2], \dots, E[P_m])$. By Jensen's inequality (since $\max$ is a convex function), the expected value of the maximum of random path durations is strictly greater than or equal to the maximum of their expected durations:
$$E\left[\max_j P_j\right] \ge \max_j E[P_j]$$
Whenever multiple parallel paths merge at an event, classical PERT systematically **underestimates** the true expected project duration and overestimates the probability of finishing on time. **Monte Carlo simulation** eliminates this bias by sampling all random activity durations jointly on each trial, computing the actual maximum path length per run, and averaging the resulting completion times.

**Common Random Numbers (CRN) with Dedicated, Synchronised Streams:**
When comparing two competing $(s, S)$ inventory policies, CRN feeds the **same random numbers** to both systems so that $\text{Cov}(X^{(1)}, X^{(2)}) > 0$, reducing the variance of the difference:
$$\text{Var}(X^{(1)} - X^{(2)}) = \text{Var}(X^{(1)}) + \text{Var}(X^{(2)}) - 2\,\text{Cov}(X^{(1)}, X^{(2)})$$
If a single shared RNG stream is used without synchronization, one policy might consume an extra random number (e.g., for a lead time when an order is triggered under policy 1 but not policy 2), causing all subsequent random numbers to **shift out of alignment** (demand variates get paired with lead-time variates, destroying positive correlation). Using **dedicated, synchronized streams** (one stream exclusively for daily demands, another exclusively for lead times) ensures identical customers/demands and lead-time conditions are compared apples-to-apples across both policies.
