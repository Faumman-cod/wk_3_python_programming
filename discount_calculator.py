def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount if discount is 20% or higher.
    
    Parameters:
    price (float): Original price of the item
    discount_percent (float): Discount percentage
    
    Returns:
    float: Final price after discount (if applicable), otherwise original price
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

print("=== Discount Calculator ===")
original_price = float(input("Enter the original price of the item:     UGX"))
discount_percentage = float(input("Enter the discount percentage: "))

final_price = calculate_discount(original_price, discount_percentage)

print("\n" + "="*30)
if discount_percentage >= 20:
    print(f"Discount applied! ({discount_percentage}% off)")
    print(f"Original price: ${original_price:.2f}")
    print(f"Discount amount: ${original_price * (discount_percentage/100):.2f}")
    print(f"Final price: ${final_price:.2f}")
else:
    print(f"No discount applied ({discount_percentage}% is less than 20%)")
    print(f"Final price: ${final_price:.2f}")
print("="*30)