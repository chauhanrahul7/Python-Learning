# Function to calculate the final amount
def calculate_amount():
    # 1. Define rates for laptop brands
    laptop_rates = {
        "acer": 25000,
        "hp": 35000,
        "dell": 45000,
        "asus": 60000,
        "apple": 80000
    }

    # 2. Input booking type and brand
    booking_type = input("Enter booking type (online/advance/window): ").lower()
    brand = input("Enter laptop brand (Acer/HP/Dell/Asus/Apple): ").lower()

    # Check if the brand exists in our records
    if brand in laptop_rates:
        base_price = laptop_rates[brand]
        discount = 0

        # 3. Determine discount based on booking type
        if booking_type == "online":
            discount = 0.10  # 10% discount
        elif booking_type == "advance":
            discount = 0.08  # 8% discount
        elif booking_type == "window":
            discount = 0.00  # No discount
        else:
            print("Invalid booking type.")
            return

        # Compute final amount
        discount_amount = base_price * discount
        final_amount = base_price - discount_amount

        # Print the result
        print(f"\nBrand: {brand.capitalize()}")
        print(f"Base Price: {base_price}")
        print(f"Discount Applied: {discount * 100}%")
        print(f"Final Payable Amount: {final_amount}")
    else:
        print("Brand not found.")

# Run the program
calculate_amount()
