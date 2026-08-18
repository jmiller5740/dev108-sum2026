#Jack Miller
#08/15/2026
#Dev 108


from decimal import Decimal
from decimal import ROUND_HALF_UP
import locale
locale.setlocale(locale.LC_ALL, 'en_US.UTF-8 ') 
 

# display a title
print("The Invoice program")
print()

choice = "y"
while choice == "y":
    
    # get the user entry
    order_total = Decimal(input("Enter order total: "))
    order_total = order_total.quantize(Decimal("1.00"), ROUND_HALF_UP)
    print()               

    # determine the discount percent
    if order_total > 0 and order_total < 100:
        discount_percent = Decimal("0")
    elif order_total >= 100 and order_total < 250:
        discount_percent = Decimal(".1")
    elif order_total >= 250:
        discount_percent = Decimal(".2")

    # calculate the results
    discount = order_total * discount_percent
    discount = discount.quantize(Decimal("1.00"), ROUND_HALF_UP)                                
    subtotal = order_total - discount
    
    tax_percent = Decimal(".05")
    sales_tax = subtotal * tax_percent
                              
    sales_tax = sales_tax.quantize(Decimal("1.00"), ROUND_HALF_UP)  

   
    

    shipping = Decimal(subtotal) * Decimal(0.085)
    invoice_total = subtotal + Decimal(sales_tax) + shipping
    shipping = shipping.quantize(Decimal("1.00"), ROUND_HALF_UP)  
    shipping = locale.currency(shipping, grouping=True)
    invoice_total = locale.currency(invoice_total, grouping=True)
    subtotal = locale.currency(subtotal, grouping=True)
 
    sales_tax = locale.currency(sales_tax, grouping=True)
    # display the results
    print("""
INVOICE TOTAL RESULTS -->

""")
    print(f"Order total:        {order_total:>12}")
    print(f"Discount amount:    {discount:>12}")
    print(f"Subtotal:           {subtotal:>12}")
    print(f"Sales tax:          {sales_tax:>12}")
    print(f"Shipping:           {shipping:>12}")
    print(f"Invoice total:      {invoice_total:>12}")
    print()
    print("Thank you for letting us create your invoice\n")


    choice = input("Continue? (y/n): ")    
    print()
    
print("Bye!")