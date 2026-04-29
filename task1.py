import numpy as np
import matplotlib.pyplot as plt

# зчитування файлу
# працює незалежно від того, чи числа записані в рядок чи стовпчик
t = np.loadtxt("events.txt") 

# сортування; необхідно на випадок, якщо дані не впорядковані
t = np.sort(t)

# кількість подій
N = np.arange(1, len(t) + 1)

plt.step(t, N, where='post')

plt.title("Графік надходження подій N(t)")
plt.xlabel("Час t")
plt.ylabel("Кількість подій N(t)")
plt.grid()

plt.show()