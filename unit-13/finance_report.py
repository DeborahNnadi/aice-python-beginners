import math

cost_price = 2500
no_of_product = 4500
total_income = cost_price * no_of_product

selling_price = 4000
logistics = 2000
total_expenses = selling_price + logistics

net_profit = total_income - total_expenses

profit_margin = net_profit / total_income

print(f" Total Income: NGN {total_income:,}")
print(f" Net Profit: NGN {net_profit:,}")
print(f"Profit Margin: {profit_margin:.1%}")
print(f"sqrt: {math.sqrt (no_of_product):.2f}")



