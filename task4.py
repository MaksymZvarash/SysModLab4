import numpy as np
import matplotlib.pyplot as plt

T = 100            # горизонт спостереження, роки
mu = 1.5           # середній інтервал між відмовами
sigma = 0.5        # стандартне відхилення

# генерація додатного нормального інтервалу
def positive_normal(mu, sigma):
    while True:
        x = np.random.normal(mu, sigma)
        if x > 0:
            return x

# генерація моментів відмов
t = 0.0
times = []

while t < T:
    tau = positive_normal(mu, sigma)  # інтервал між відмовами
    t += tau
    if t <= T:
        times.append(t)

# кількість подій у часі
N = np.arange(1, len(times) + 1)

print("Кількість відмов за 100 років:", len(times))

plt.figure(figsize=(10, 5))
plt.step(times, N, where='post')
plt.title("Потік відмов ліхтарів (100 років)")
plt.xlabel("t (роки)")
plt.ylabel("Кількість відмов N(t)")
plt.grid()
plt.show()

intervals = np.diff([0] + times)

plt.figure(figsize=(8, 5))
plt.hist(intervals, bins=20)
plt.title("Гістограма інтервалів між відмовами")
plt.xlabel("Інтервал (роки)")
plt.ylabel("Частота")
plt.grid()
plt.show()