import matplotlib.pyplot as plt

fig, ax = plt.subplots()
months = [1, 2, 3, 4, 5, 6]
sales = [100, 200, 300, 400, 500, 600]

# Khai báo figure và axes
fig, ax = plt.subplots()

ax.plot(months, sales, color='red', linestyle="dotted", marker="o")
# plt.scatter(months, sales)

ax.set_title("Biểu đồ doanh thu tháng 11-2025")
ax.set_xlabel("Thời gian")
ax.set_ylabel("Giá trị")

# Xuất sơ đồ
# fig.savefig("doang_thu_2_quy_dau_nam_2025.pdf", bbox_inches='tight', dpi=300)

# Hiển thị biểu đồ
plt.show()