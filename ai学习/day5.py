def add_expense(expenses):
   total=float(input("输入金额:"))
   expenses.append(total)   

expenses = []
add_expense(expenses)
print("添加成功")
print(expenses)
