def show_total(expenses):
    total = 0

    for n in expenses:
        total += n

    print("总开销:", total)

expenses = (50,30,20)

show_total(expenses)