def currency_converter():
    exchange_rate = 18
    print("Currency Converter")
    print("1. ZAR to USD")
    print("2. USD to ZAR")
    option = input("choose your option (1 or 2): ")
    if option == "1":
        zar = float(input("enter your amount in rand: "))
        usd = zar / exchange_rate
        print(f"R{zar} is equal to ${usd}")
    elif option == "2":
        usd = float(input("enter your amount in dollar: "))
        zar = usd * exchange_rate
        print(f"${usd} is equal to R{zar}")
    else:
        print("Invalid option")
if __name__ == "__main__":
    currency_converter()