# Pizza Order Cost Calculator
# This is my first python program for calculating pizza costs

# Welcome message
print("Welcome to the Pizza Order Cost Calculator!")
print("-------------------------------------------")

# Get inputs
print("What size pizza do you want?")
size = input("(small/large): ").lower()

print("How many toppings do you want?")
num_toppings = int(input("Enter number: "))

print("How far is the delivery?")
distance = float(input("Enter miles: "))

# Calculate base cost
if size == "small":
    base_cost = 8
else:
    if size == "large":
        base_cost = 12
    else:
        print("Invalid size, using small")
        base_cost = 8
        size = "small"

# Calculate toppings cost
toppings_cost = num_toppings * 1

# Make sure toppings cost is not negative
if toppings_cost < 0:
    toppings_cost = 0

# Calculate delivery fee
if distance <= 5:
    delivery_fee = 2
else:
    extra_miles = distance - 5
    delivery_fee = 2 + extra_miles

# Calculate total
total = base_cost + toppings_cost + delivery_fee

# Print order summary
print("")
print("Order Summary:")
print("Pizza Size: " + size.capitalize())
print("Base Cost: $" + str(base_cost))
print("Toppings (" + str(num_toppings) + "): $" + str(toppings_cost))
print("Delivery (" + str(distance) + " miles): $" + str(delivery_fee))
print("-------------------------------------------")
print("TOTAL COST: $" + str(total))



