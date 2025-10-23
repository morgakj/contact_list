cart ={
    "justice" : {},
    "jay": {},
    "Temi":{}
}

# next thing to do is  the summary, to calculate how much everyone spend in buying the items and the total money spend for the three friends
# next is to use oop to implement the cart system
cart=justice=jay=Temi=cart
cart["justice"].update({"biscuit":2000})
cart["jay"].update({"maltina":3000})
cart["Temi"].update({"conflake":5000})

cart["justice"].update({"chinchin":400})
print(cart)
print(justice)
if "Temi" in cart:
    print("congratulations")
else:
    print(" name not found!")
#print(cart.clear())
