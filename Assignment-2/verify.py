import math

print("=== ASSIGNMENT 2 VERIFICATION ===\n")

# Q1: (M, N) Periodic Review Inventory System
M, N = 12, 4
demands = [4, 2, 3, 2, 3, 4, 1, 2, 5, 3, 2, 1]
lead_times = {4: 1, 8: 2, 12: 0}
inv = 12
pending = {}
sum_end = 0
sum_short = 0
total_demand = 0
num_orders = 0

print("Q1 Inventory Table:")
for d in range(1, 13):
    rec = pending.get(d, 0)
    beg = inv + rec
    dem = demands[d - 1]
    total_demand += dem
    end = beg - dem
    shortage = 0
    if end < 0:
        shortage = -end
        end = 0
    order_qty, lt = 0, "-"
    if d % N == 0:
        order_qty = M - end
        lt = lead_times[d]
        if order_qty > 0:
            num_orders += 1
            arr_day = d + lt + 1
            pending[arr_day] = pending.get(arr_day, 0) + order_qty
    inv = end
    sum_end += end
    sum_short += shortage
    print(f"Day {d:2d}: Rec={rec:2d}, Beg={beg:2d}, Dem={dem}, End={end:2d}, Short={shortage}, Order=({order_qty:2d}, {lt})")

print(f"\nAvg Ending Inv = {sum_end}/12 = {sum_end/12:.4f}")
print(f"Service Level = ({total_demand}-{sum_short})/{total_demand} = {(total_demand-sum_short)/total_demand:.4f}")
print(f"Costs: Order={num_orders*120}, Hold={sum_end*3}, Short={sum_short*25}, Total={num_orders*120 + sum_end*3 + sum_short*25}\n")

# Q2: Statistical Testing
seq = [0.32, 0.58, 0.74, 0.89, 0.45, 0.61, 0.23, 0.14, 0.67, 0.82,
       0.91, 0.50, 0.38, 0.71, 0.85, 0.42, 0.19, 0.63, 0.77, 0.28]
bins = [0, 0, 0, 0]
for v in seq:
    if v < 0.25:
        bins[0] += 1
    elif v < 0.50:
        bins[1] += 1
    elif v < 0.75:
        bins[2] += 1
    else:
        bins[3] += 1
E = len(seq) / 4
chi2 = sum((o - E) ** 2 / E for o in bins)
print(f"Q2a Bins={bins}, Chi2={chi2:.4f}")

signs = ["+" if seq[i] > seq[i - 1] else "-" for i in range(1, len(seq))]
runs = 1 + sum(1 for i in range(1, len(signs)) if signs[i] != signs[i - 1])
n_seq = len(seq)
mu_a = (2 * n_seq - 1) / 3
sd_a = math.sqrt((16 * n_seq - 29) / 90)
z0 = (runs - mu_a) / sd_a
print(f"Q2b Signs={' '.join(signs)}, Runs={runs}, mu_a={mu_a:.4f}, sd_a={sd_a:.4f}, Z0={z0:.4f}\n")

# Q3: Special and Transformation Methods
u1, u2 = 0.25, 0.60
r = math.sqrt(-2 * math.log(u1))
z1 = r * math.cos(2 * math.pi * u2)
z2 = r * math.sin(2 * math.pi * u2)
print(f"Q3a Z1={z1:.4f}, Z2={z2:.4f}, X1={50 + 8*z1:.4f}, X2={50 + 8*z2:.4f}")

U = [0.25, 0.60, 0.45, 0.72, 0.90, 0.55]
thresh = math.exp(-1.5)
P = 1.0
n_pois = 0
for u in U[2:]:
    P *= u
    if P < thresh:
        break
    n_pois += 1
print(f"Q3b Poisson N={n_pois}\n")

# Q4c: NaSch Traffic CA
L, vmax = 12, 4
pos = [1, 5, 9]
vel = [3, 2, 4]
v1 = [min(v + 1, vmax) for v in vel]
gaps = [(pos[(i + 1) % 3] - pos[i] - 1) % L for i in range(3)]
v2 = [min(v1[i], gaps[i]) for i in range(3)]
v3 = list(v2)
if v3[1] > 0:
    v3[1] -= 1
pos_next = [(pos[i] + v3[i]) % L for i in range(3)]
print(f"Q4c v1={v1}, gaps={gaps}, v2={v2}, v3={v3}, pos_next={pos_next}\n")

# Q5a: Batch Means CI
batches = [3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1]
k = len(batches)
mean_b = sum(batches) / k
s_b = math.sqrt(sum((x - mean_b) ** 2 for x in batches) / (k - 1))
hw = 2.365 * s_b / math.sqrt(k)
print(f"Q5a Mean={mean_b:.4f}, s={s_b:.4f}, HW={hw:.4f}, CI=[{mean_b-hw:.4f}, {mean_b+hw:.4f}]")
