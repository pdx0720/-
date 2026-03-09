import json
import os

def add_expense(expenses):
    text = input("输入金额和备注(空格分开): ")
    parts = text.split()

    amount = float(parts[0])
    note = parts[1]

# 在这里判断分类
    if note in ("午餐","早餐","晚餐","咖啡"):
       category = "餐饮" 
    elif note in ("打车", "地铁", "公交"):
        category = "交通"
    elif note in ("电影", "游戏"):
        category = "娱乐"
    else:
        category = "其他"    

    expenses.append({"amount": amount,"note": note,"category": category})
   
    
    print("添加成功")
    input("按回车键返回主菜单...") 
def show_expenses(expenses):
    if not expenses:
        print("暂无记录")
        return

    print("\n当前记录:")
    for item in expenses:
        print(f"{item['amount']}  {item['note']}  {item['category']}")
def show_total(expenses):
    total = 0
    for item  in expenses:
            total += item ["amount"]
    print("总开销:", total)
def show_category_summary(expenses):
    category_stats= {} 
    for item in expenses:
        cat = item["category"]
        amount = item["amount"]
        if cat not in category_stats:
           category_stats[cat] = [amount,1]
        else:
            category_stats[cat][0] += amount 
            category_stats[cat][1] += 1
    print("\n===分类统计===")
    for cat, stats in category_stats.items():
        total = stats[0]
        count = stats[1]
        avg = total / count
        print(f"{cat}: {count}笔，共{total}元，平均{avg:.1f}元")

def save_data(expenses, filename="data.json"):
    """保存数据到文件"""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)
    print("数据已保存")

def load_data(filename="data.json"):
    """从文件加载数据"""
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    return [] 


expenses = load_data() 
while True:
    print("\n1 添加开销")
    print("2 查看记录")
    print("3 查看总额")
    print("4 类别及金额")
    print("5 保存并退出")
    choice = input("选择: ")
   
    if choice == "1":
       add_expense(expenses)
    elif choice == "2":
        show_expenses(expenses)
    elif choice == "3":
        show_total(expenses) 
    elif choice == "4": 
        show_category_summary(expenses)
    elif choice == "5":
        save_data(expenses)
        print("程序退出 👋")
        break
    else:
         print("输入错误，请重新选择 🔄")