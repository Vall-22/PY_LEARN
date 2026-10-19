# Define the drink menu
menu = {
        "Beer": 800,
        "Wine": 2000,
        "Cocktail": 1500,
        "Vodka": 1000,
        "Soda": 100,
        "Juice": 100,
        "water": 100,
}
alcoholic_drinks = {"Beer", "Wine", "Cocktail", "Vodka"}

def display_menu():
    print("\n--- drink Menu ---")
    for drink, price in menu.items():
        alcoholic = "Alcoholic" if drink in alcoholic_drinks else "(non alcoholic)"
        print(f"{drink}: {price:.2f} {alcoholic}")
        print("-----\n")

def verify_age():
    # legal drinking age is 21
    min_age: int = 21

    age = input("Please enter your age: ")
    if age < min_age:
        print("Sorry, you are not allowed to buy alcoholic drinks")

def place_order():
    print("Welcome to Iris bar")
    display_menu()

    drink = input("Choose preferred drink: ")
    if drink in alcoholic_drinks:
        print("Age verification required for alcoholic drinks")
        if not verify_age():
    print("Sorry, you must be 21 years or older to purchase alcoholic drinks")
    print("Would you like to order a non-alcoholic drink instead?")

def payment_process(amount):
    print(f"Your total is: Ksh{amount} ")
    payment_method = input("Please enter your payment method (cash/m-pesa/card): ")
    if payment_method in ('cash', 'm-pesa', 'card'):
        print(f"Payment of Ksh{amount} is: {payment_method}. Thank you!")
    else:
        print("Invalid payment method.")



        













