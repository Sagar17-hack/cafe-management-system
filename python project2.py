menu = {
    'pizaa' : 50,
    'pasta' : 60,
    'salad' : 80,
     'coffee' : 100,
     'burger' : 65 ,

}

print("Welcome to python restautant")
print("menu")
for item, price in menu.items():
    print(f"{item}:Rs{price}")

#rint("pizaa: rs 50 \npasta: rs60\nsalad: rs80\ncoffee: rs100\nburger: rs 65")
order_total = 0
item_1 = input("ter the name of item you would like to order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f" your item {item_1} has been added to your order")

else :
    print(f"order item {item_1} is not avaiable yet!")

another_order = input("do you want to add another item ?(yes/no)").lower()
if another_order == "yes":
    item_2 = input("enter the name of second item = ").lower()
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"item{item_2}  has been added to order")
        
    else:
        print(f"sorry item{item_2} is not avaible ")

     
    

print(f"The total amount of item is to pay{order_total}")

