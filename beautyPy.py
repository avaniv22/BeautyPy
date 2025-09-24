
import random

from datetime import datetime


# Product database

products = {
    "Skincare": {
        "Sunscreen": {
            "Aqualogica": {"price": 499, "stock": 20},
            "Minimalist": {"price": 549, "stock": 15},
            "Plum": {"price": 399, "stock": 25},
            "Dot n Key": {"price": 599, "stock": 10},
            "Clinique": {"price": 1200, "stock": 8},
            "Cetaphil": {"price": 650, "stock": 12},
        },
        "Moisturizer": {
            "Aqualogica": {"price": 499, "stock": 18},
            "Doctor Sheths": {"price": 699, "stock": 14},
            "Minimalist": {"price": 599, "stock": 10},
            "Estee Lauder": {"price": 1800, "stock": 5},
            "Clinique": {"price": 1400, "stock": 7},
            "Cetaphil": {"price": 550, "stock": 15},
        },
        "Serum": {
            "Plum": {"price": 699, "stock": 9},
            "Love Beauty and Planet": {"price": 799, "stock": 10},
            "The Ordinary": {"price": 1200, "stock": 6},
            "Clinique": {"price": 1600, "stock": 4},
            "Pilgrims": {"price": 850, "stock": 12},
        },
    },

    "Makeup": {
        "Lipstick": {
            "Charlotte Tilbury": {"price": 2500, "stock": 5},
            "MAC": {"price": 1800, "stock": 8},
            "Kay Beauty": {"price": 999, "stock": 10},
            "Huda Beauty": {"price": 2200, "stock": 6},
            "Kylie Cosmetics": {"price": 2300, "stock": 4},
            "Dior": {"price": 3000, "stock": 3},
        },
        "Blush": {
            "Dior": {"price": 3200, "stock": 4},
            "Charlotte Tilbury": {"price": 2800, "stock": 5},
            "Estee Lauder": {"price": 2600, "stock": 6},
            "MAC": {"price": 2100, "stock": 7},
            "Sugar Cosmetics": {"price": 799, "stock": 15},
            "Yves Saint Laurent": {"price": 3500, "stock": 3},
        },
        "Concealer": {
            "Charlotte Tilbury": {"price": 2700, "stock": 5},
            "MAC": {"price": 2200, "stock": 6},
            "Kay Beauty": {"price": 1400, "stock": 7},
            "Huda Beauty": {"price": 2500, "stock": 5},
            "Kylie Cosmetics": {"price": 2600, "stock": 3},
            "Dior": {"price": 3000, "stock": 2},
        },
    },

    "Haircare": {
        "Shampoo": {
            "Loreal Paris": {"price": 499, "stock": 20},
            "Love Beauty and Planet": {"price": 599, "stock": 15},
            "Tresemme": {"price": 450, "stock": 25},
            "BBlunt": {"price": 550, "stock": 10},
            "Pantene": {"price": 400, "stock": 18},
            "Bare Anatomy": {"price": 650, "stock": 12},
        },
        "Conditioner": {
            "Loreal Paris": {"price": 520, "stock": 20},
            "Love Beauty and Planet": {"price": 620, "stock": 15},
            "Tresemme": {"price": 480, "stock": 25},
            "BBlunt": {"price": 570, "stock": 10},
            "Pantene": {"price": 430, "stock": 18},
            "Bare Anatomy": {"price": 670, "stock": 12},
        },
        "Serum": {
            "Loreal Paris": {"price": 750, "stock": 8},
            "Love Beauty and Planet": {"price": 850, "stock": 7},
            "Tresemme": {"price": 650, "stock": 10},
            "BBlunt": {"price": 700, "stock": 6},
            "Pantene": {"price": 620, "stock": 9},
            "Bare Anatomy": {"price": 900, "stock": 5},
        },
    },
}

# To flatten the code

"""
To store the nested three tier dictionary into a single level list for  easy access    


"""
def flatten_products(pro_dict):

    flat = []

    pro_id = 1

    for category, subcats in pro_dict.items():

        for subcat, items in subcats.items():

            for brand, info in items.items():

                flat.append({
                    "id": pro_id,
                    "category": category,
                    "subcategory": subcat,
                    "brand": brand,
                    "price": info["price"],
                    "stock": info["stock"]
                })

                pro_id += 1  

    return flat



#<------------------global----------------->


users = [{"username":"Avani","password":"1234","orders":[]}]

coupons = {"BLUSH20":0.20,"PINK10":0.10,"FIFTY50":0.50}

cart =[]


# To show products

def show_products(product_list):

    for p in product_list:

        print(f"{p['id']:>2}.[{p['category']} > {p['subcategory']}] {p['brand']} - ₹{p['price']} (Stock: {p['stock']})")


# To search products

def search_products(product_list,keyword):

    return [p for p in product_list if keyword.lower() in p["brand"].lower() or keyword.lower() in p["subcategory"].lower()]

# print(search_products(fp,"aqualogica"))


# To sort products

def sort_products(product_list,key="price"):

    return sorted(product_list,key= lambda x:x[key])



# soretd_products = sort_products(fp,key = "stock")

# for i in soretd_products:

#     print(i)


# To filter by brand 

def filter_products(product_list,key,value):

  return [p for p in product_list if str(p.get(key, '')).lower() == value.lower()]


def filter_by_price(product_list,min_price,max_price):

    return [p for p in product_list if min_price <=p["price"] <= max_price]






# <-------------------AUTHENTICATION------------------------>


# to register new users

def register(users):

    username = input("Enter ur user name:").strip()

    for u in users:

        if u["username"].lower() == username.lower():

            print("Username already taken. Try using another username.Thank you")

            return None
    
    password = input("Enter ur security password:").strip()

    new_user = {"username" : username,"password":password , "orders" :[]}

    users.append(new_user)

    print(f"Welcome {username} . Account successfully created")

    return new_user


# login for exisiting users

def login(users):

    username = input("Enter ur username:").strip()

    password = input("enter ur password:").strip()

    for user in users:

        if user["username"].lower() == username.lower() and user["password"].lower() == password.lower():

            print(f"Welcome {username} . U are successfully logined in.")

            return user
        
    print("Invalid credentials.")

    return None


# Authenticate function

def authenticate(users):

    while True:

        print("1.Register \n 2.Login \n 3.Exit")

        choice = input("enter ur choice:")

        if choice =="1":

            user = register(users)

            return user
        
        elif choice == "2":

            user = login(users)

            return user
        
        elif choice =="3":

            print("Goodbye")

            return None

        else:

            print("Invalid choice")


# <--------------------cart operations--------------------------------->

# Shopping

# Add to cart


def add_to_cart(products_list):

    try:
        pid = int(input("Enter the Product ID you want to add: "))

    except ValueError:

        print(" Invalid Product ID.")

        return

    
    product = None

    for p in products_list:

        if p["id"] == pid:

            product = p

            break

    if not product:

        print(" Product not found.")

        return

    print(f"Selected Product: {product['brand']} - ₹{product['price']} (Stock: {product['stock']})")


    try:

        qty = int(input("Enter quantity: "))

    except ValueError:

        print(" Invalid quantity.")

        return

    if qty <= 0:

        print(" Quantity must be at least 1.")

        return
    
    if qty > product["stock"]:

        print(f"Not enough stock. Available: {product['stock']}")

        return
    


    existing = None

    for item in cart:

        if item["product"]["id"] == pid:

            existing = item

            break

    if existing:

        if existing["qty"] + qty > product["stock"]:

            print(f" Cannot add more than {product['stock']} total.")

            return
        
        existing["qty"] += qty

        print(f" Updated cart: {existing['qty']} x {product['brand']}")

    else:

        cart.append({"product": product, "qty": qty})

        print(f" Added {qty} x {product['brand']} to cart.")


    ans = input("Want product recommendations based on your preferences? (y/n): ").strip().lower()

    if ans == 'y':
        
        beauty_quiz_recommendations(products_list)






# <---------------view cart------------------->


def view_cart():

    if not cart:

        print("Cart is Empty!")

        return 
    
    total = 0

    for i in cart:

        subtotal = i["product"]["price"] * i["qty"]

        print(f"{i['product']['brand']} x{i['qty']} ::> ₹{subtotal}")

        total += subtotal

    print(f"Total ::> {total}")



    # <-----------------remove from cart--------------------->


def remove_from_cart():

    if not cart:

        print("Cart is empty!")

        return
    
    view_cart()

    try:
    
        pid = int(input("enter the id of the product u want to remove:"))

        for i,item in enumerate(cart):

            if item["product"]["id"] == pid:

                cart.pop(i)

                print(f"{item["product"]} is removed successfully.")

                return

            else:

                print("Product id not found.")


    except ValueError:

        print("Invalid input.")




# Spin the wheel reward


def spin_the_wheel():

    print("\n🎡 Spinning the wheel...")

    rewards = [0, 0.05, 0.10, 0.20, 0.30]  

    reward = random.choice(rewards)

    if reward > 0:

        print(f" You won {int(reward*100)}% off!")

    else:

        print("Better luck next time!")

    return reward





# print receipt


def print_receipt(cart,total,discount,spin_discount):

    print("\n🧾 --- Receipt --- 🧾")

    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    print("-"*45)

    for item in cart:

        brand = item["product"]["brand"]

        qty = item["qty"]

        price = item["product"]["price"]

        subtotal = price * qty

        print(f"{brand:20} x {qty:<3} ₹{subtotal}")

    print("-"*45)

    if discount > 0:

        print(f"Discount applied is {int(discount*100)}%")

    if spin_discount > 0:

        print(f"Spin discount applied is {int(spin_discount*100)}%")

    print(f"total payable amount {total:2f}")

    print("-"*45)

    print("Thank You for shopping with us!")




# Checkout



def checkout(user):

    if not cart:

        print("Cart is empty!")

        return
    
    total = sum(item["product"]["price"]*item["qty"] for item in cart)

    spin_discount = spin_the_wheel()

    coupon = input("Enter your coupon code (or press Enter to skip): ").upper()

    discount = coupons.get(coupon, 0)
    
    if discount > 0:

        print(f" Coupon applied: {int(discount*100)}% off")

    
    total -= total * spin_discount
    total -= total * discount

    for item in cart:

        item["product"]["stock"] -= item["qty"]


    user["orders"].append({"items": cart.copy(), "total": total})

    print_receipt(cart, total, discount, spin_discount)

    cart.clear()






# beauty quiz product recommendations

def beauty_quiz_recommendations(product_list):

    print("Lets recommend products based on your preferences and likes.")

    skin_type = input("enter ur skin type (Oily,Dry,Combination,Sensitive):").strip().capitalize()

    likes = input("What do u like us to recommend (Skincare,Makeup or Haircare):").strip().capitalize()

    recommended = []

    for p in product_list:

        if p["category"] == likes:

            recommended.append(p)


    if recommended:

        print("\n✨ Recommended for you:")

        for r in recommended[:3]:

            print(f"- {r['brand']} ({r['subcategory']}) - ₹{r['price']}")

    else:

        print("Sorry!.No product recommendations matching ur likes.")



# <--------------------Main Program------------------------->



def main():

    flat_products = flatten_products(products)

    # product_lookup = {p['id']: p for p in flat_products}

    user = authenticate(users)

    if not user:

        return

    while True:

        print("\n===== MINI NYKAA MENU =====")
        print("1. View Products")
        print("2. Filter Products")
        print("3. Add to Cart")
        print("4. View Cart")
        print("5. Remove from Cart")
        print("6. Checkout")
        print("7. Exit")

        choice = input("Choose option: ")

        if choice == "1":

            show_products(flat_products)

        elif choice == "2":

            print("\n--- Filter Products ---")

            print("1. By Brand")
            print("2. By Price Range")

            filter_choice = input("Choose filter option: ")


            if filter_choice == "1":

                brand = input("Enter brand name: ")

                show_products(filter_products(flat_products, "brand", brand))

            elif filter_choice == "2":

                try:

                    min_price = int(input("Enter minimum price: "))
                    max_price = int(input("Enter maximum price: "))

                    show_products(filter_by_price(flat_products, min_price, max_price))

                except ValueError:

                    print(" Invalid price input.")

            else:

                print("Invalid choice.")


        elif choice == "3":

            add_to_cart(flat_products)

        elif choice == "4":

            view_cart()

        elif choice == "5":

            remove_from_cart()

        elif choice == "6":

            checkout(user)

        elif choice == "7":

            print("Goodbye!")

            break

        else:

            print("Invalid choice. Try again.")



if __name__ == "__main__":

    main()












































    


    

        




















        






    








# 




            
        

    












