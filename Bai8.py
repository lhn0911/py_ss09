import matplotlib.pyplot as plt

months = list(range(1, 13))
temperature = [20, 22, 25, 28, 30, 32, 31, 30, 28, 26, 23, 21]
rainfall = [10, 15, 30, 120, 200, 250, 280, 220, 150, 80, 30, 15]

fig, ax = plt.subplots()

ax.plot(months, temperature, color='red', linestyle='-', label="Nhiệt độ (°C)")
ax.scatter(months, rainfall, color='blue', s=80, label="Lượng mưa (mm)")

ax.set_title("Nhiệt độ và lượng mưa Hà Nội 2025")
ax.set_xlabel("Tháng")
ax.set_ylabel("Giá trị")
ax.grid(True)
ax.legend()

plt.show()
