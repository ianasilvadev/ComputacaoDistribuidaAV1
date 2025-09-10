import math, random
import matplotlib.pyplot as plt

def disp_analitica(n, k, p):
    s = 0.0
    for i in range(k, n + 1):
        s += math.comb(n, i) * (p ** i) * ((1 - p) ** (n - i))
    return s

def disp_simulada(n, k, p, runs=20000, seed=42):
    rnd = random.Random(seed)
    ok = 0
    for _ in range(runs):
        ativos = sum(1 for _ in range(n) if rnd.random() <= p)
        if ativos >= k:
            ok += 1
    return ok / runs

p = 0.95
ns = [1, 3, 5, 10, 15, 20]
runs = 50000
seed = 123

def ks_para(n): return [("k=1", 1), (f"k=ceil(n/2)={(n+1)//2}", (n+1)//2), (f"k=n={n}", n)]

print("n".rjust(3), "k".rjust(14), "Analítico".rjust(12), "Simulado".rjust(12), sep="  ")
for n in ns:
    for klabel, k in ks_para(n):
        a = disp_analitica(n, k, p)
        s = disp_simulada(n, k, p, runs=runs//2, seed=seed)
        print(f"{n:>3}  {klabel:>14}  {a:12.8f}  {s:12.8f}")

def serie(policy_idx):
    anal, sim = [], []
    for n in ns:
        k = ks_para(n)[policy_idx][1]
        anal.append(disp_analitica(n, k, p))
        sim.append(disp_simulada(n, k, p, runs=runs, seed=seed))
    return anal, sim

anal_k1,   sim_k1   = serie(0)
anal_kmid, sim_kmid = serie(1)
anal_kn,   sim_kn   = serie(2)

plt.figure(figsize=(8,5))
plt.plot(ns, anal_k1,   label="Analítico k=1")
plt.plot(ns, anal_kmid, label="Analítico k=ceil(n/2)")
plt.plot(ns, anal_kn,   label="Analítico k=n")
plt.scatter(ns, sim_k1,   label="Simulado k=1")
plt.scatter(ns, sim_kmid, label="Simulado k=ceil(n/2)")
plt.scatter(ns, sim_kn,   label="Simulado k=n")
plt.xlabel("n (número de servidores)")
plt.ylabel(f"Disponibilidade (p={p})")
plt.ylim(0, 1.02)
plt.title("Ex. 1.2 — Disponibilidade (analítico × simulado)")
plt.legend()
plt.tight_layout()
plt.savefig("ex1_2_min_grafico.png", dpi=160)
plt.show()
print("\nGráfico salvo em: ex1_2_min_grafico.png")
