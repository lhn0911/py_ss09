import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 200)
y = x**3

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(x, y, color='red', linewidth=3)
ax.set_title("Đồ thị hàm bậc ba y = x³")
ax.set_xlabel("Giá trị x")
ax.set_ylabel("Giá trị y")
ax.grid(True, linestyle="--", alpha=0.6)

plt.show()
