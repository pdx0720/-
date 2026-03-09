
def add_expense(expenses):
    amount=float(input("输入金额:"))
    note = input("请输入备注: ")
    expenses.append({"amount": amount, "note": note})  

    print("添加成功")
    input("按回车键返回主菜单...") 
def show_expenses(expenses):
    print("当前记录：")
    for item in expenses:
        print(item["amount"],"-",item["note"])

    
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
