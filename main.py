import pycountry

# print("List of countries:")
# for country in pycountry.countries:
#     print(country.name)

italy = pycountry.countries.get(name='ITALY')
if italy:
    print(f"\nDetails of Italy:")
    print(f"Name: {italy.name}")
    print(f"Alpha-2 Code: {italy.alpha_2}")
    print(f"Alpha-3 Code: {italy.alpha_3}")
    print(f"Numeric Code: {italy.numeric}")
else:
    print("Country not found.")

currency = pycountry.currencies.get(name='us Dollar')
if currency:
    print(f"\nDetails of US Dollar:")
    print(f"Name: {currency.name}")
    print(f"Alpha-3 Code: {currency.alpha_3}")
    print(f"Numeric Code: {currency.numeric}")
else:
    print("\n\nCurrency not found.")