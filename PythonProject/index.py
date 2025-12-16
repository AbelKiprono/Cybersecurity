#format specifiers = {:flags} format a value based on what flags are inserted

# .(numbers)f = round to that many decimal places (fixed point)
# :(number) = allocate that many spaces
# : 03 = allocate and zero pad that many spaces
# :< = left justify
# :> = right justify
# :^ = center align
# :+ = use a plus value to indicate a  positive value
# := = place signa to leftmost position
# :  = insert a space before a positive number
# :, = comma separator

price1 = 3000.14159
price2 = -9870.65
price3 = 1200.34
print(f"Price 1 is ${price1:,.2f}")
print(f"Price 2 is ${price2:,.2f}")
print(f"Price 3 is ${price3:,.2f}")
