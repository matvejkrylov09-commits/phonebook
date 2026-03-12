from pprint import pprint
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

pprint(contacts_list)

# Техническая правка: выравниваем строки до 7 колонок
for contact in contacts_list:
    while len(contact) < 7:
        contact.append("")

# 1. Нормализуем ФИО
for contact in contacts_list[1:]:
    fio = " ".join(contact[:3]).split()
    contact[:3] = fio + [""] * (3 - len(fio))

# 2. Нормализуем телефоны
pattern = r"(\+7|8)\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(?:\s*\(?(доб.)\s*(\d+)\)?)?"
replacement = r"+7(\2)\3-\4-\5 \6\7"

for contact in contacts_list[1:]:
    contact[5] = re.sub(pattern, replacement, contact[5]).strip()

# 3. Объединяем дубли по Фамилии и Имени
unique_contacts = {}

for contact in contacts_list[1:]:
    key = (contact[0], contact[1])

    if key not in unique_contacts:
        unique_contacts[key] = contact
    else:
        saved_contact = unique_contacts[key]
        for i in range(len(contact)):
            if saved_contact[i] == "":
                saved_contact[i] = contact[i]

# Собираем финальный список
contacts_list = [contacts_list[0]] + list(unique_contacts.values())

# Сохраняем результат
with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(contacts_list)