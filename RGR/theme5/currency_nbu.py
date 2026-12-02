import requests


NBU_API_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"
SUPPORTED_CURRENCIES = {"USD", "EUR", "PLN"}


def get_nbu_rates() -> dict[str, float]:
    response = requests.get(NBU_API_URL, timeout=10)
    response.raise_for_status()
    data = response.json()

    rates = {}
    for item in data:
        code = item.get("cc")
        rate = item.get("rate")
        if code in SUPPORTED_CURRENCIES and rate is not None:
            rates[code] = float(rate)
    return rates


try:
    rates = get_nbu_rates()
    currency = input("Введіть валюту (USD, EUR, PLN): ").strip().upper()
    if currency not in SUPPORTED_CURRENCIES:
        print("Помилка: підтримуються лише USD, EUR, PLN.")
    elif currency not in rates:
        print("Помилка: не вдалося знайти курс обраної валюти у відповіді НБУ.")
    else:
        amount = float(input("Введіть кількість валюти: ").replace(",", "."))
        if amount < 0:
            print("Помилка: кількість не може бути від'ємною.")
        else:
            uah_amount = round(amount * rates[currency], 2)
            print(f"Курс НБУ для {currency}: {rates[currency]} грн")
            print(f"Результат: {amount} {currency} = {uah_amount} грн")
except ValueError:
    print("Помилка: введіть коректне числове значення.")
except requests.RequestException as err:
    print("Помилка запиту до API НБУ:", err)