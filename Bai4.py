import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2*np.pi, 200)
y1 = np.sin(x)
y2 = np.cos(x)

fig, ax = plt.subplots()
ax.plot(x, y1, color='blue')
ax.plot(x, y2, color='red', linestyle='--')
ax.set_title("So sánh sin(x) và cos(x)")
ax.set_xlabel("Trục x")
ax.set_ylabel("Giá trị")
ax.grid(True)
ax.legend(["sin(x)", "cos(x)"])

plt.show()
