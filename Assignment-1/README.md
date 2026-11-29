# UCS751: Simulation & Modelling — Assignment 1

- **Name:** Sujal Mallick
- **Roll Number:** 102303266

---

## Q1. Single-Server FIFO Queue

### (a) Hand-Simulation Table
Customer 1 arrives at $t = 0$. For each customer $i$, I calculate arrival time as $\text{Arrival}_{i-1} + \text{IAT}_i$, service start as $\max(\text{Arrival}_i, \text{End}_{i-1})$, and service end as $\text{Start}_i + \text{Service}_i$. Waiting time is $\text{Start}_i - \text{Arrival}_i$, time in system is $\text{End}_i - \text{Arrival}_i$, and idle time is $\max(0, \text{Arrival}_i - \text{End}_{i-1})$.

| Customer | IAT (min) | Arrival Time | Service Time | Service Start | Service End | Wait in Queue | Time in System | Server Idle |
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

### (b) Performance Metrics
Here we first find the averages directly from the table totals for the 8 customers:
- **Average waiting time in queue:** $W_q = \frac{21}{8} = \mathbf{2.625\text{ minutes}}$.
- **Probability an arriving customer waits:** Customers 2 through 8 all wait, so $P(\text{Wait}) = \frac{7}{8} = \mathbf{0.875}$ ($87.5\%$).
- **Average time in system:** $W = \frac{51}{8} = \mathbf{6.375\text{ minutes}}$.
- **Server utilisation:** Total busy time is 30 min out of 30 min, so $\rho = \frac{30}{30} = \mathbf{1.00}$ ($100\%$). The teller never goes idle in this window.

### (c) Why Mean Queue Length Must Be Time-Weighted
Queue length $L_q(t)$ stays constant between events and only jumps at arrivals or service starts. A simple event average $\frac{1}{K}\sum_{k=1}^K L_q(t_k)$ treats every jump equally, even if one queue size lasted 20 minutes and another lasted 1 minute. Using the time-weighted area $\bar{L}_q = \frac{1}{T}\int_0^T L_q(t)\,dt = \frac{1}{T}\sum_k L_q(t_k)\Delta t_k$ weights each length by how long it actually lasted, which matches the true expected queue size and satisfies Little's Law ($\bar{L}_q = \lambda W_q$).

---

## Q2. LCG and Statistical Testing

Given $X_{n+1} = (9 X_n + 5) \bmod 16$ with $a = 9$, $c = 5$, $m = 16$, and $X_0 = 3$.

### (a) Hull–Dobell Theorem Check
Now we check all three Hull–Dobell conditions for full period $m = 16$:
1. $\gcd(c, m) = \gcd(5, 16) = 1$, so $c$ and $m$ are coprime. (Holds)
2. The only prime factor of $m = 16 = 2^4$ is $2$. Since $a - 1 = 8$ and $2 \mid 8$, this holds.
3. Because $4 \mid 16$, we also need $4 \mid (a - 1)$. Here $4 \mid 8$, so this holds too.

Since all three conditions pass, the generator has a **full period of $m = 16$**.

### (b) First 8 Uniform Random Numbers
Using $R(n) = X(n)/16$:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $X(n)$ | 0 | 5 | 2 | 7 | 4 | 9 | 6 | 11 |
| $R(n)$ | **0.0000** | **0.3125** | **0.1250** | **0.4375** | **0.2500** | **0.5625** | **0.3750** | **0.6875** |

### (c) Kolmogorov–Smirnov Test ($\alpha = 0.05$, $N = 5$)
Null hypothesis $H_0$: $R(1),\dots,R(5) \sim \text{Uniform}(0,1)$. Alternative $H_1$: not uniform. Sorting the first 5 values gives $0.0000, 0.1250, 0.2500, 0.3125, 0.4375$.

| $i$ | $R_{(i)}$ | $i/N$ | $(i-1)/N$ | $D_i^+ = \frac{i}{N} - R_{(i)}$ | $D_i^- = R_{(i)} - \frac{i-1}{N}$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 0.0000 | 0.20 | 0.00 | 0.2000 | 0.0000 |
| 2 | 0.1250 | 0.40 | 0.20 | 0.2750 | $-0.0750$ |
| 3 | 0.2500 | 0.60 | 0.40 | 0.3500 | $-0.1500$ |
| 4 | 0.3125 | 0.80 | 0.60 | 0.4875 | $-0.2875$ |
| 5 | 0.4375 | 1.00 | 0.80 | **0.5625** | $-0.3625$ |

From the table, $D = \max(D^+, D^-) = \mathbf{0.5625}$. Comparing against the critical value $D(0.05, 5) = 0.565$, we see $0.5625 < 0.565$, so we **fail to reject $H_0$** at $\alpha = 0.05$.

### (d) Why 1D Tests Miss Multi-Dimensional Failure (RANDU)
Chi-Square and KS tests only check whether single numbers look uniform on $[0,1]$, not whether consecutive tuples $(R_n, R_{n+1}, R_{n+2})$ fill 3D space. A classic example is IBM's RANDU ($X_{n+1} = 65539 X_n \bmod 2^{31}$), which passes 1D tests but satisfies $X_{n+2} - 6X_{n+1} + 9X_n \equiv 0 \pmod{2^{31}}$. Because of that relation, all 3D points land on just **15 parallel planes** in $[0,1]^3$, ruining multi-dimensional simulations.

---

## Q3. Non-Uniform Random Variate Generation

Given stream: $U = \{0.20, 0.75, 0.40, 0.85, 0.15\}$.

### (a) Inverse Transform Method (Exponential, Mean = 5 min, $\lambda = 0.2\text{ min}^{-1}$)
Setting $F(x) = 1 - e^{-\lambda x} = U$ gives $X = -\frac{1}{\lambda}\ln(1 - U) = -5\ln(1 - U)$. Substituting the first three uniforms:
- $U(1) = 0.20 \implies X_1 = -5\ln(0.80) \approx \mathbf{1.1157\text{ min}}$
- $U(2) = 0.75 \implies X_2 = -5\ln(0.25) \approx \mathbf{6.9315\text{ min}}$
- $U(3) = 0.40 \implies X_3 = -5\ln(0.60) \approx \mathbf{2.5541\text{ min}}$

### (b) Composition Method
The mixture CDF is $F(x) = 0.65\,F_1(x) + 0.35\,F_2(x)$, where $F_1$ is $\text{Uniform}[2,6]$ and $F_2$ is $\text{Exp}(\text{mean}=10)$. Using $(U(4), U(5)) = (0.85, 0.15)$, $U(4) = 0.85 > 0.65$ picks the second component ($F_2$). Plugging $U(5) = 0.15$ into $-10\ln(1 - U)$ gives:
$$X = -10\ln(1 - 0.15) = -10\ln(0.85) \approx \mathbf{1.6252\text{ min}}$$

### (c) Acceptance–Rejection Method
Here $f(x) = 3x^2$ and $g(x) = 1$ on $[0,1]$. The tightest bounding constant is $c = \max_{x \in [0,1]} \frac{f(x)}{g(x)} = \max_{x \in [0,1]} 3x^2 = \mathbf{3}$ (at $x=1$). To generate a variate, draw $U_1, U_2 \sim \text{Uniform}(0,1)$, set $X = U_1$, and accept $X$ if $U_2 \le \frac{f(X)}{c\,g(X)} = X^2$ (otherwise repeat). Since the acceptance probability is $1/c = 1/3$, it takes $c = 3$ trials on average, and with 2 uniforms per trial that comes out to $2 \times 3 = \mathbf{6}$ uniforms per accepted variate.

---

## Q4. Petri Nets and Cellular Automata

### (a) Petri Net for Mutual Exclusion
For two processes A and B sharing one mutex place, the 5-tuple $PN = (P, T, F, W, M_0)$ is:
- $P = \{p_{A,\text{idle}},\, p_{A,\text{crit}},\, p_{B,\text{idle}},\, p_{B,\text{crit}},\, p_{\text{mutex}}\}$, $T = \{t_{A,\text{enter}},\, t_{A,\text{exit}},\, t_{B,\text{enter}},\, t_{B,\text{exit}}\}$
- $F = \{(p_{A,\text{idle}}, t_{A,\text{enter}}), (p_{\text{mutex}}, t_{A,\text{enter}}), (t_{A,\text{enter}}, p_{A,\text{crit}}), (p_{A,\text{crit}}, t_{A,\text{exit}}), (t_{A,\text{exit}}, p_{A,\text{idle}}), (t_{A,\text{exit}}, p_{\text{mutex}}), (p_{B,\text{idle}}, t_{B,\text{enter}}), (p_{\text{mutex}}, t_{B,\text{enter}}), (t_{B,\text{enter}}, p_{B,\text{crit}}), (p_{B,\text{crit}}, t_{B,\text{exit}}), (t_{B,\text{exit}}, p_{B,\text{idle}}), (t_{B,\text{exit}}, p_{\text{mutex}})\}$
- $W(f) = 1 \;\forall f \in F$, $M_0 = [1,\, 0,\, 1,\, 0,\, 1]^T$

The incidence matrix $A$ (rows: $p_{A,\text{idle}}, p_{A,\text{crit}}, p_{B,\text{idle}}, p_{B,\text{crit}}, p_{\text{mutex}}$; cols: $t_{A,\text{enter}}, t_{A,\text{exit}}, t_{B,\text{enter}}, t_{B,\text{exit}}$) is:
$$A = \begin{pmatrix}
-1 &  1 &  0 &  0 \\
 1 & -1 &  0 &  0 \\
 0 &  0 & -1 &  1 \\
 0 &  0 &  1 & -1 \\
-1 &  1 & -1 &  1
\end{pmatrix}$$

Taking $y^T = [0,\, 1,\, 0,\, 1,\, 1]$ gives $y^T A = [0,\, 0,\, 0,\, 0] = \mathbf{0}^T$. So for every reachable marking $M$:
$$M(p_{A,\text{crit}}) + M(p_{B,\text{crit}}) + M(p_{\text{mutex}}) = y^T M_0 = 1$$
Since token counts cannot be negative, $M(p_{A,\text{crit}})$ and $M(p_{B,\text{crit}})$ can never both be $\ge 1$ at the same time. That proves mutual exclusion.

### (b) Why Petri Nets Scale Better Than DFAs
With $n$ concurrent processes of $k$ states each, a DFA has to build the full Cartesian product of states, which explodes to $O(k^n)$ global states. A Petri net only adds places and transitions locally per process, so its size grows linearly as $O(n \cdot k)$ while tokens track concurrency.

### (c) 1-D Cellular Automaton (Rule 90)
Using $s(i, t+1) = s(i-1, t) \oplus s(i+1, t)$ on a 9-cell periodic grid:
- $t = 0$: `[0, 0, 0, 0, 1, 0, 0, 0, 0]`
- $t = 1$: `[0, 0, 0, 1, 0, 1, 0, 0, 0]`
- $t = 2$: `[0, 0, 1, 0, 0, 0, 1, 0, 0]`
- $t = 3$: `[0, 1, 0, 1, 0, 1, 0, 1, 0]`

Synchronous updates need double-buffering (two arrays) because every cell at $t+1$ must read its neighbors' values at time $t$. If we overwrote the same array in-place, the next cell would read an already-updated $t+1$ neighbor instead of time $t$.

---

## Q5. Experiment Design, PERT, and Variance Reduction

### (a) Run-Length and Precision
Given $n_0 = 40$, $s = \text{Rs.\,}620$, $z_{0.975} = 1.96$, and $E = \text{Rs.\,}80$:
$$n = \left\lceil \left(\frac{1.96 \times 620}{80}\right)^2 \right\rceil = \lceil 230.7361 \rceil = \mathbf{231\text{ runs}}$$
Because $n \propto 1/E^2$ (equivalently $E \propto 1/\sqrt{n}$), cutting the error margin in half requires $4\times$ as many simulation runs. That is the square-root law.

### (b) Terminating vs. Steady-State Simulations
A terminating simulation has a clear start and end event (like a bank's 9-to-5 shift), while a steady-state simulation estimates long-run behavior as $t \to \infty$. To remove warm-up bias, Replication–Deletion runs $R$ independent replications and drops the first $l$ observations from each, whereas Batch Means runs one long simulation, drops one warm-up $l$, and splits the rest into $k$ batches. The main trade-off is that Replication–Deletion wastes $R \cdot l$ warm-up data, while Batch Means only wastes $l$ data but risks autocorrelation if the batches are too short.

### (c) PERT Merge-Event Bias and Synchronised CRN
Classical PERT takes the maximum of expected path durations, $\max_j E[P_j]$, instead of $E[\max_j P_j]$. By Jensen's inequality for $\max$, $E[\max_j P_j] \ge \max_j E[P_j]$, so PERT underestimates completion time whenever parallel paths merge. Monte Carlo avoids this by sampling all activity durations in every run and taking the actual maximum each time.

When comparing two $(s,S)$ inventory policies, CRN reduces variance of the difference by inducing $\text{Cov}(X^{(1)}, X^{(2)}) > 0$. If both policies share one unsorted RNG stream, one policy ordering more often will consume extra lead-time random numbers and shift the stream out of sync. Using separate, dedicated streams for demand and lead time keeps both policies facing the exact same random events.
