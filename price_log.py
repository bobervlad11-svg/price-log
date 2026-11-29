import requests
import json
from datetime import datetime

def save_data(data, filename):
    with open(filename, "w") as f:
        json.dump(data, f)
        
def load_data(filename):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return{}

def add_record(coin, price):
    log = load_data("price_log.json")
    if coin not in log:
        log[coin] = []
    now = datetime.now()
    date_time = now.strftime("%Y-%m-%d %H:%M:%S")  #year = %Y month = %m day = %d time = %H:%M:%S
    log[coin].append({"time": date_time, "price": price})
    save_data(log, "price_log.json")

def get_price(coin):
    url= f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd"
    response = requests.get(url)
    data = response.json() 
    return data[coin]["usd"]

def record_prices(coins):
    for coin in coins:
        try:
            price = get_price(coin)
        except KeyError:
            print(f"Не удалось получить цену {coin}, пропускаю") 
            continue
        add_record(coin, price)

def show_history(coin):
    log = load_data("price_log.json")
    if coin not in log:
        print("Вы не добавляли такой монеты")
        return
    for record in log[coin]:
        print(f"{record['time']} - ${record['price']}")

def show_stats(coin):
    log = load_data("price_log.json")
    if coin not in log:
        print("Вы не добавляли такой монеты")
        return
    if not log[coin]:
        print("Нет данных по этой монете")
        return
    records = log[coin]
    amount = len(records)
    lowest = records[0]["price"]
    highest = records[0]["price"]
    for record in records:
        price = record["price"]    
        if price < lowest:
            lowest = price     
        if price > highest:
            highest = price
    print(f"Всего записей: {amount}")
    print(f"Минимум: ${lowest}")
    print(f"Максимум: ${highest}")

    last = records[-1]["price"]
    first = records[0]["price"]
    percent = round((last - first) / first * 100, 2)
    if percent >= 0:
        text = f"+{percent}"
    else:
        text = f"{percent}"
    print(f"Последняя: ${last}")
    print(f"Изменение: {text}%")


while True:
    print("Записать цены - 1")
    print("История монеты - 2")
    print("Статистика монеты - 3")
    print("Выход - 4")
    choice = input("Выбор: ")
    if choice == "1":
        info = input("Запишите монеты через запятую: ").lower()
        coins = [coin.strip() for coin in info.split(",") if coin.strip()]
        if not coins:
            print("Вы ничего не ввели")
            continue
        record_prices(coins) 
    elif choice == "2":
        coin = input("Напишите название монеты: ").strip().lower()
        show_history(coin)
    elif choice == "3":
        coin = input("Напишите название монеты: ").strip().lower()
        show_stats(coin)
    elif choice == "4":
        break
    else:
        print("Нет такого варианта выбора")

