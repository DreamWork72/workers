import time
import os
import json

os.system("cls")

def time_and_sleep():
    time.sleep(3)
    os.system("cls")

def enter_to_next():
    input("Введите Enter чтобы продолжить. . .")
    os.system("cls")

try:
    with open("worker.json", "r", encoding="utf-8") as f:
        workers = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    workers = []

while True:
    choise = input("1 - Просмотр всех работников\n2 - Добавить работника\n3 - Очистить список")
    if choise == '1':
        if len(workers) == 0:
            print("Cписок пуст")
            enter_to_next()
        else:
            print("\nСписок всех работников:")
            for idx, w in enumerate(workers, start=1):
                print(f"{idx}. {w['name']} — {w['job']}")
            enter_to_next()
    elif choise == '2':
        name = input("Введите полное имя работника: ")
        job = input("Введите должность работника: ")
        new_worker = {"name": name, "job": job}
        workers.append(new_worker)
        with open("worker.json", "w", encoding="utf-8") as f:
            json.dump(workers, f, ensure_ascii=False, indent=4)
        print("Сохраненно")
    elif choise == '3':
        workers = []
        with open("worker.json", "w", encoding="utf-8") as f:
            json.dump(workers, f)   
        print("Очищенно")
        enter_to_next()
