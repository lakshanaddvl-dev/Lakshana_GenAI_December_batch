# Question 3: Online Shopping Discount Eligibility

# Accept order amount and membership status
order_amount = float(input("Enter the order amount: ₹"))
membership = input("Are you a member? (yes/no): ").strip().lower()

# Validate the order amount
if order_amount < 0 or order_amount > 100000:
    print("Invalid order amount. Amount must be between ₹0 and ₹1,00,000.")

# Validate membership status
elif membership not in ("yes", "no"):
    print('Invalid membership status. Please enter "yes" or "no".')

else:
    discount_percentage = 0

    # Check discount eligibility
    if order_amount >= 5000:
        discount_percentage = 15

    elif membership == "yes" and order_amount >= 2000:
        discount_percentage = 10

    else:
        discount_percentage = 0

    # Calculate discount and final payable amount
    discount_amount = order_amount * discount_percentage / 100
    final_amount = order_amount - discount_amount

    # Display order details
    print("\n--- Order Summary ---")
    print("Original Amount: ₹", order_amount)
    print("Discount Percentage:", discount_percentage, "%")
    print("Discount Amount: ₹", discount_amount)
    print("Final Payable Amount: ₹", final_amount)

    # Display eligibility status
    if discount_percentage > 0:
        print("Eligibility Status: Eligible for discount.")
    else:
        print("Eligibility Status: Not eligible for discount.")