import numpy as np
import matplotlib.pyplot as plt

t = np.loadtxt("events2.txt")
t = np.sort(t)

# інтервали між подіями
tau = np.diff(t)

mean_tau = np.mean(tau)
var_tau = np.var(tau, ddof=1)  # ddof=1 - це вибіркова дисперсія

print("Вибіркове середнє:", mean_tau)
print("Вибіркова дисперсія:", var_tau)

# Гістограма
plt.figure(figsize=(8, 5))
plt.hist(tau, bins=20)
plt.title("Гістограма інтервалів між подіями")
plt.xlabel("Інтервал")
plt.ylabel("Частота")
plt.grid()
plt.show()

# Емпірична функція розподілу
tau_sorted = np.sort(tau)
n = len(tau)
F = np.arange(1, n + 1) / n

plt.figure(figsize=(8, 5))
plt.step(tau_sorted, F, where='post')
plt.title("Емпірична функція розподілу")
plt.xlabel("x")
plt.ylabel("F(x)")
plt.grid()
plt.show()