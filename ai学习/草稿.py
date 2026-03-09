items = [
    {"name": "苹果", "price": 6.5, "count": 3},
    {"name": "香蕉", "price": 4.2, "count": 5},
    {"name": "橙子", "price": 7.0, "count": 2}
]

# 表头
print(f"{'商品':<4}{'单价':>6}{'数量':>6}{'小计':>6}")
total = 0
for item in items:
    subtotal = item["price"] * item["count"]
    total += subtotal
    print(f"{item['name']:<6}{item['price']:>6.2f}{item['count']:>6}{subtotal:>8.2f}")
print("-" * 28)
print(f"总计：{total:>18.2f} 元")