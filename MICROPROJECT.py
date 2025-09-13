import numpy as np 

cars = np.array(["Maruti", "Hyundai", "BMW", "Tesla", "Mercedes", "Ferrari", "Alto"])  
prices = np.array([500000, 800000, 3500000, 6000000, 2000000, 60000000, 200000])  

print("=== Car Dealer System ===")
print("Available Cars:")
for i in range(len(cars)):
    print(f"{i+1}. {cars[i]} - Rs.{prices[i]}")

choice = int(input("Enter the car number you want to buy: "))

if choice >= 1 and choice <= len(cars):
    car_name = cars[choice-1]
    base_price = prices[choice-1]

    print(f"\nYou selected: {car_name}")
    print(f"Base Price: Rs.{base_price}")

 
    tax = base_price * 0.10  
    discount = 20000 if base_price > 1000000 else 10000

    final_price = base_price + tax - discount

    print(f"Tax (10%): Rs.{tax}")
    print(f"Discount: Rs.{discount}")
    print(f"👉 Final Price: Rs.{final_price}")

else:
    print("❌ Invalid choice, try again.")
