import numpy as np
import matplotlib.pyplot as plt

k = 5  # ступені вільності
T = 10 # час спостереження

# генерується лямбда
xi = np.random.normal(0, 1, k)
lambda_ = np.sum(xi**2)

print("Згенерована лямбда:", lambda_)

# генерується пуассонівський процес
t = 0
times = []

while t < T:
    # інтервал між подіями
    tau = np.random.exponential(1 / lambda_)
    t += tau
    
    if t <= T:
        times.append(t)

N = np.arange(1, len(times) + 1)

plt.step(times, N, where='post')

plt.title(f"Потік подій з випадковою інтенсивністю лямбда={lambda_:.2f}")
plt.xlabel("t")
plt.ylabel("N(t)")
plt.grid()

plt.show()