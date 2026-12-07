#Arden Cristino S. Mercado II
#8-Adelfa

order = []

for i in range(1,6):
    food = input("Please enter the food you would like to order: ")
    order.append(food)

print("Current Orders: ", order)
food = input("Please enter the additional food you would like to order: ")
order.append(food)
print("Current Orders: ", order)
food = input("Please enter the priority order")
order.insert(0,food)
print("Current Orders: ", order)

value = input("Please enter the value of the order to be checked")
if value in order:
    print(("Occurences: ", order.count(value)))
    print("first Index: ", order.index(value))
else:
    print("not in order")

value = input("Please enter the order to be removed")
order.remove(value)
print("Current Orders: ", order)

order.pop()

print("sorted: ", order.sort)
print("Final list: ", order)
print("number of orders: ", len(order))
