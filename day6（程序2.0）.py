def load_expenses():
    expenses = []
    try:
        with open("expenses.txt","r",encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split()
                amount = float(parts[0])
                note = parts[1]
                category = parts[2]

                expenses.append({
                    "amount":amount,
                    "note":note,
                    "category":category
                })
    except FileNotFoundError:
        print("提示：数据文件不存在，将创建新文件。")
    except Exception as e:    
        print(f"读取文件时发生错误：{e}，将使用空数据启动。")

    return expenses
def add_expense(expenses):
     while True:
        text = input("输入金额和备注(空格分开): ")
        parts = text.split()
        if len(parts) < 2:
            print("格式错误：请确保输入了金额和备注，用空格分开")
            continue  
        try:
            amount = float(parts[0])
        except ValueError:
            print("金额错误：金额必须是数字")
            continue  
        note = parts[1]
        break 
     if note in ("午餐", "早餐", "晚餐", "咖啡"):
         category = "餐饮"
     elif note in ("打车", "地铁", "公交"):
         category = "交通"
     elif note in ("电影", "游戏"):
         category = "娱乐"
     else:
         category = "其他"

     expenses.append({"amount": amount, "note": note, "category": category})
     with open("expenses.txt", "a", encoding="utf-8") as f:
        f.write(f"{amount} {note} {category}\n")

     print("添加成功")
     input("按回车键返回主菜单...")
def show_expenses(expenses):
    if not expenses:
        print("暂无记录")
        return

    print("\n当前记录:")
    for item in expenses:
        print(f"金额:{item['amount']}  |备注:{item['note']}  |分类:{item['category']}")
        print("=" * 30)
    input("按回车键返回主菜单...")
def show_total(expenses):
    total = 0
    for item  in expenses:
            total += item ["amount"]
    print("总开销:", total)

expenses = load_expenses()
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