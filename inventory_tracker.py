inventory = {
    "Rice": 25,
    "Beans": 18,
    "Milk": 10,
    "Bread": 30
}

#Display all products and quantities.
# print(inventory)
print()
print("--------------- Inventory ---------------")
for key,value in inventory.items():
    print(f"{key} => {value}")
print("-----------------------------------------")



#Ask the user for a product name.
# If the product exists:
# Show its quantity.
product = input("Enter product: ").strip().capitalize()
if inventory.get(product):
    print(f"{product} is available")
    print(f"Quantity => {inventory[product]}")
else:
    print(f"{product} is not available")


#Ask the user if they want to add stock.
print("Do you want to add stock?")
choice = input("(y/n): ").strip().lower()
if choice == 'y':
    prod = input("Enter product: ").strip().capitalize()
    if inventory.get(prod):
        quantity = int(input("Quantity to add: ").strip())
        inventory[prod] +=quantity
        print("Quantity added!")
        print(f"Updated inventory => {prod}:{inventory[prod]}")

else:
    print("Alright then!")

#Find the item with the highest quantity
highest_quant = 0 #1 - 25, 
item_key = None

for key, value in inventory.items():   #4 items 1 2 3 4
    if value > highest_quant:
        highest_quant = value
        item_key = key

# highest_item = max(inventory,key=inventory.get)


print(f"Highest quanity: {item_key}")


#Next tasks
#1.Calculate total items in stock
#2.Show only products with quantity below 10
#3.Make it a continuous running program like we did in movie_list program
    
