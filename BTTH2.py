total_revenue = 0
count = 0
for i in range(1, 8):
    revenue = float(input(f"Nhập doanh thu ngày {i}: "))
    total_revenue += revenue
    average_revenue = total_revenue / 7
    if revenue > 5000000:
        count += 1
print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {total_revenue} VNĐ")
print(f"Daonh thu trung bình mỗi ngày: {average_revenue}")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VNĐ): {count} ngày")
