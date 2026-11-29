import math

print("=== ASSIGNMENT 1 VERIFICATION ===\n")

# Q1: Single-Server Queuing System
iats = [0, 3, 2, 5, 1, 4, 6, 2]
services = [4, 5, 3, 2, 6, 3, 4, 3]
arrivals = []
t = 0
for iat in iats:
    t += iat
    arrivals.append(t)

start_times = []
end_times = []
wait_times = []
sys_times = []
idle_times = []

prev_end = 0
for i in range(len(iats)):
    arr = arrivals[i]
    srv = services[i]
    start = max(arr, prev_end)
    end = start + srv
    wait = start - arr
    sys_t = end - arr
    idle = max(0, arr - prev_end)
    
    start_times.append(start)
    end_times.append(end)
    wait_times.append(wait)
    sys_times.append(sys_t)
    idle_times.append(idle)
    prev_end = end

print("Q1 Table:")
print("Cust | IAT | Arr | Srv | Start | End | Wait | Sys | Idle")
for i in range(8):
    print(f"{i+1:4d} | {iats[i]:3d} | {arrivals[i]:3d} | {services[i]:3d} | {start_times[i]:5d} | {end_times[i]:3d} | {wait_times[i]:4d} | {sys_times[i]:3d} | {idle_times[i]:4d}")

avg_wait = sum(wait_times) / 8
prob_wait = sum(1 for w in wait_times if w > 0) / 8
avg_sys = sum(sys_times) / 8
total_time = end_times[-1]
total_service = sum(services)
total_idle = sum(idle_times)
utilization = total_service / total_time

print(f"\nAvg Wait = {sum(wait_times)}/8 = {avg_wait:.4f} min")
print(f"Prob(Wait) = {sum(1 for w in wait_times if w > 0)}/8 = {prob_wait:.4f}")
print(f"Avg Time in System = {sum(sys_times)}/8 = {avg_sys:.4f} min")
print(f"Total Service = {total_service}, Total Time = {total_time}, Total Idle = {total_idle}")
print(f"Utilization rho = {total_service}/{total_time} = {utilization:.4f} ({utilization*100:.2f}%)\n")

# Q2: LCG and KS Test
x = 3
xs = []
rs = []
for _ in range(8):
    x = (9 * x + 5) % 16
    xs.append(x)
    rs.append(x / 16.0)

print("Q2 LCG:")
for i, (xi, ri) in enumerate(zip(xs, rs), 1):
    print(f"n={i}: X({i}) = {xi:2d}, R({i}) = {ri:.4f}")

r5 = sorted(rs[:5])
print("\nQ2 KS Test on R(1)..R(5) sorted:", [round(v, 4) for v in r5])
d_plus = []
d_minus = []
N = 5
for i, val in enumerate(r5, 1):
    dp = i / N - val
    dm = val - (i - 1) / N
    d_plus.append(dp)
    d_minus.append(dm)
    print(f"i={i}: R_(i)={val:.4f}, i/N={i/N:.2f}, D+={dp:.4f}, D-={dm:.4f}")
d_stat = max(max(d_plus), max(d_minus))
print(f"D = max(D+, D-) = {d_stat:.4f} vs D_crit = 0.565\n")

# Q3: Non-Uniform Random Variates
U = [0.20, 0.75, 0.40, 0.85, 0.15]
print("Q3a Exponential (mean=5, lambda=0.2):")
for idx in range(3):
    u = U[idx]
    x_val = -5 * math.log(1 - u)
    print(f"U({idx+1}) = {u:.2f} -> X = -5 * ln(1 - {u:.2f}) = {x_val:.4f} min")

print("\nQ3b Composition Method (U(4)=0.85, U(5)=0.15):")
x_comp = -10 * math.log(1 - U[4])
print(f"U(4)={U[3]:.2f} > 0.65 -> Complex issue (Exp, mean=10), X = -10 * ln(1 - {U[4]:.2f}) = {x_comp:.4f} min\n")

# Q4c: Cellular Automata Rule 90
grid = [0, 0, 0, 0, 1, 0, 0, 0, 0]
print("Q4c Rule 90 (9-cell periodic):")
print(f"t = 0: {grid}")
for step in range(1, 4):
    new_grid = []
    for i in range(9):
        left = grid[(i - 1) % 9]
        right = grid[(i + 1) % 9]
        new_grid.append(left ^ right)
    grid = new_grid
    print(f"t = {step}: {grid}")

# Q5a: Sample Size
z = 1.96
s = 620
E = 80
n_exact = (z * s / E) ** 2
print(f"\nQ5a Sample Size: n = ({z} * {s} / {E})^2 = {n_exact:.4f} -> ceil = {math.ceil(n_exact)}")
