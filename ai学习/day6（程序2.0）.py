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
expenses = []
while True:
    print("1 添加开销")
    print("2 查看记录")
    print("3 查看总额")
    print("4 退出")
    choice = input("选择: ")
   
    if choice == "1":
       add_expense(expenses)
    elif choice == "2":
        show_expenses(expenses)
    elif choice == "3":
        show_total(expenses) 
    elif choice == "4":
        print("程序退出 👋")
        break
    else:
         print("输入错误，请重新选择 🔄")