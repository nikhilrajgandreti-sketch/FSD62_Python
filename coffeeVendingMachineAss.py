# Welcoming the user to the coffee vending machine
print("Welcome to Coffee Vending Machine")

# store the data on available resources in a dictionary
availableResources = {"milk": 1000, "coffee": 500, "water": 5000}
# store the data about ingredients for an item in the menu,inside a dictonary
recipes = {
    "hotwater":   {"milk": 0,   "coffee": 0,  "water": 200},
    "milkcoffee": {"milk": 50,  "coffee": 10, "water": 150},
    "latte":      {"milk": 100, "coffee": 15, "water": 200},
    "espresso":   {"milk": 0,   "coffee": 18, "water": 60},
}
# prices for each item in the menu is feeded to a dictonary
items = {"hotwater": 5, "milkcoffee": 25, "latte": 40, "espresso": 30}

# since assignment is confined to only for loop, a fixed iteration of 500 is chosen
for _ in range(500):
    # showing what are the available quantites are an this moment in the an iteration
    print("-"*50)
    print("Quantities available are:")
    print(f"Milk powder: {availableResources['milk']} g")
    print(f"Coffee powder: {availableResources['coffee']} g")
    print(f"Water: {availableResources['water']} ml")
    print("-"*50)
    # showing the menu of items available for purchase from coffee vending machine
    print("Menu:")
    print(f"hotwater - ₹{items['hotwater']}")
    print(f"milkcoffee - ₹{items['milkcoffee']}")
    print(f"latte - ₹{items['latte']}")
    print(f"espresso - ₹{items['espresso']}")
    print("-"*50)
    # Asking the customer, to pick their item of purchase from the menu
    product = input("Enter the item you want to purchase(type 'off' to stop): ").strip().lower()
    # they can stop ordering then choose 'off'
    if product == "off":
        print("Thank you visiting us. Hope to see you soon!")
        print("Machine is shutting down.")
        break
    # if customer pick an item not in the menu, prompting the customer to pick valid item
    if product not in items:
        print("Your required item is not in the menu.")
        print("Please choose an item from the menu")
        continue
# error handling is used, to avoid the error that will break the loop
# when entering strings instead of a number
    try:
        # Asking the customer how many cups of items they want
        quantity = int(input("Enter the number of cups(min: 1 cup): "))
    except ValueError:
        print("Invalid input, please enter a number.")
        continue
        # can't pick less a cup or zero cup which is invalid
    if quantity <= 0:
        print("Invalid number, Unable to dispense the order, start a fresh order")
        continue
    #now confirming whether we have resources to make the customer order
    print("Checking for available resources to make the item.....")
    print(f"Available resources are: {availableResources}")
    # using dictonary comprehension instead of for loop for less visible noise
    #Also checking how much quantity required to make the order
    required = {ingredient: quantity * amountPerCup
                for ingredient, amountPerCup in recipes[product].items()}
    print(f"Required resources are: {required}")
    print("-"*50)
# or as we can use for loop
#for ingredient, amountpercup in resources[product].items():
#               resources[product][ingredient] = quantity * amountpercup
# print(f"Required resources are: {resources[product]}")

# checking for required quantity for the ingredients of the item is less than the what's available
    if (required["milk"] <= availableResources["milk"] and
            required["coffee"] <= availableResources["coffee"] and
            required["water"] <= availableResources["water"]):
        # After go ahead signal from conditional statement, we prompt customer to make the payment
        print("ORDER CONFIRMED")
        print("-"*50)
        requiredPayment = quantity * items[product]
        # showing how much customer have to pay
        print(f"Please pay ₹{requiredPayment} for purchase")
        # taking in the amount the customer paid
        submittedPayment = int(input("Enter the amount for purchase ₹"))

        # checking the transcations is valid or not , if valid go through this transaction or else, start a fresh
        if submittedPayment < requiredPayment:
            print(f"Insufficient payment. Required ₹{requiredPayment}, "
                  f"received ₹{submittedPayment}. Order cancelled. You may make an order again.")
            continue
        # checking for balance to be paid back to the customer
        change = submittedPayment - requiredPayment
        if change:
            print(f"Return back the change to the customer: ₹{change}")
        # decrementing the availableResources after each order been made.
        availableResources["milk"] -= required["milk"]
        availableResources["coffee"] -= required["coffee"]
        availableResources["water"] -= required["water"]
        print("-"*50)
        print(f"Order for {quantity} {product} dispensed successfully!, Please collect the your item")
        print("-"*50)
    else:
        print(f"Insufficient resources for {product}. Required "
              f"{required['milk']}g milk, {required['coffee']}g coffee, "
              f"{required['water']}ml water. But available are "
              f"{availableResources['milk']}g, {availableResources['coffee']}g, "
              f"{availableResources['water']}ml")

    if availableResources["milk"]==0 or availableResources["coffee"]==0 or availableResources["water"]==0:
        print("Coffee Vending Machine is out of service")
        break
