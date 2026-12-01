n = int(input())
totals = {}

for _ in range(n):
    name, amount = input().split()
    totals[name] = totals.get(name, 0) + int(amount)

total_cash = 0
top_name = ""
top_total = -1

for name in totals:
    print(f"{name}: {totals[name]}")
    total_cash += totals[name]
    if totals[name] > top_total:
        top_name = name
        top_total = totals[name]

print("Total cash:", total_cash)
print(f"Top contributor: {top_name} ({top_total})")