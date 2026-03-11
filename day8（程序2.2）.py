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
def get_category(note):
        if note in ("午餐", "早餐", "晚餐", "咖啡"):
           return  "餐饮"
        elif note in ("打车", "地铁", "公交"):
           return  "交通"
        elif note in ("电影", "游戏"):
           return  "娱乐"
        else:
           return  "其他"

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
     category = get_category(note)
     
     expenses.append({"amount": amount, "note": note, "category": category})
     with open("expenses.txt", "a", encoding="utf-8") as f:
        f.write(f"{amount} {note} {category}\n")

     print("添加成功")
     input("按回车键返回主菜单...")
def show_expenses(expenses):
    if not expenses:
        print("暂无记录")
        input("按回车键返回主菜单...")
        return

    print("\n当前记录:")
    print("=" * 35)  
    for i,item in enumerate(expenses):
        
        print(f"第{i+1}条  金额:{item['amount']}  |备注:{item['note']}  |分类:{item['category']}")
        if i != len(expenses) - 1:
           print("-" * 35)  

    print("=" * 35)  
    input("按回车键返回主菜单...")

def calculate_total(expenses):
    total = 0
    for item  in expenses:
        total += item ["amount"]
    return total
def show_total(expenses):

    total = calculate_total(expenses)
    print("总开销:", total)
    input("按回车键返回主菜单...")
def calculate_category_totals(expenses):
    totals = {"餐饮": 0,"交通": 0,"娱乐": 0,"其他": 0}
    for item in expenses:
        category = item["category"]
        amount = item["amount"]
        totals[category] += amount
       
    return totals
def show_category_totals(expenses):
    totals = calculate_category_totals(expenses)
    print("\n分类统计:")
    print("=" * 30)
    for category, amount in totals.items():
        print(f"{category}: {amount}")

    print("=" * 30)
    input("按回车键返回主菜单...")

expenses = load_expenses()
while True:    
    print("1 添加开销")
    print("2 查看记录")
    print("3 查看总额")
    print("4 查看分类统计")
    print("5 退出")
    choice = input("选择: ")
    if choice == "1":
       add_expense(expenses)
    elif choice == "2":
        show_expenses(expenses)
    elif choice == "3":
        show_total(expenses) 
    elif choice == "4":
        show_category_totals(expenses)   
    elif choice == "5":
        print("程序退出 👋")
        break
    else:
         print("输入错误，请重新选择 🔄")