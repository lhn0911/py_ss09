import matplotlib.pyplot as plt

products = ["Áo", "Quần", "Giày", "Túi", "Mũ", "Tất"]
sales = [150, 120, 200, 90, 65, 80]

fig, ax = plt.subplots()
bars = ax.bar(products, sales, color="green", edgecolor="black")

for bar, value in zip(bars, sales):
    ax.text(bar.get_x() + bar.get_width()/2, value, str(value),
            ha="center", va="bottom", color="white", fontweight="bold")

ax.set_title("Doanh số bán hàng tháng 10/2025")
ax.set_xlabel("Sản phẩm")
ax.set_ylabel("Doanh số (triệu)")

plt.show()
