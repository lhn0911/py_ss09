import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y = x**2

fig, ax = plt.subplots()
ax.plot(x, y)
ax.set_title("Biểu đồ đầu tay của Nam")
ax.set_xlabel("Trục x")
ax.set_ylabel("Trục y")
ax.grid(True, linestyle="--")

plt.show()
