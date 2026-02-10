# Pizza Order Cost Calculator

A Python script that calculates the total cost of a pizza order based on size, toppings, and delivery distance.

## Overview

This program was created as part of a Python programming lab exercise to demonstrate practical application of:
- User input with `input()` function
- Conditional statements (if-elif)
- Arithmetic operations
- F-string formatting

## Pricing Structure

| Item | Cost |
|------|------|
| Small Pizza | $8.00 |
| Large Pizza | $12.00 |
| Each Topping | $1.00 |
| Delivery (first 5 miles) | $2.00 |
| Delivery (each additional mile) | $1.00 |

## How to Run

1. Make sure you have Python installed (version 3.6 or higher recommended)
2. Open a terminal or command prompt
3. Navigate to the project directory
4. Run the script:
   ```bash
   python pizza_order_cost.py
   ```

## Usage

The program will prompt you for:
1. **Pizza size**: Enter "small" or "large"
2. **Number of toppings**: Enter a number (0 or more)
3. **Delivery distance**: Enter distance in miles (0 for pickup)

After entering the information, the program will display a detailed breakdown of costs and the total order amount.

## Example Output

```
Welcome to the Pizza Order Cost Calculator!
-------------------------------------------
Enter pizza size (small/large): large
Enter number of toppings: 3
Enter delivery distance in miles: 8

Order Summary:
Pizza Size: Large
Base Cost: $12.00
Toppings (3): $3.00
Delivery (8.0 miles): $5.00
-------------------------------------------
TOTAL COST: $20.00
```

## Features

- **Flexible input**: Pizza size is case-insensitive
- **Input validation**: Handles invalid size inputs by defaulting to small
- **Detailed breakdown**: Shows individual cost components
- **Decimal formatting**: All monetary values displayed with 2 decimal places
- **Pickup option**: Enter 0 miles for free delivery (only $2 fee applies)

## Test Cases

| Pizza Size | Toppings | Distance | Expected Total |
|------------|----------|----------|----------------|
| small | 0 | 0 | $8.00 |
| small | 2 | 3 | $8 + $2 + $2 = $12.00 |
| large | 0 | 5 | $12 + $0 + $2 = $14.00 |
| large | 5 | 10 | $12 + $5 + $7 = $24.00 |

## Files

- `pizza_order_cost.py` - Main Python script
- `README.md` - This documentation file
- `PLAN.md` - Implementation planning document

## Learning Outcomes

This project demonstrates proficiency in:
1. Using Python's `input()` function for user interaction
2. Implementing decision-making with conditional statements
3. Performing arithmetic calculations
4. Formatting output with f-strings
5. Writing clean, commented code

