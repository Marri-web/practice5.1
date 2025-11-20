# 1. Словник (Дані)
countries = {
    "Ukraine": [603.7, 41.1, "Europe"],
    "China": [9597.0, 1412.0, "Asia"],
    "Canada": [9985.0, 38.0, "North America"],
    "Brazil": [8516.0, 214.0, "South America"],
    "Nigeria": [923.8, 218.0, "Africa"],
    "India": [3287.0, 1408.0, "Asia"],
    "Egypt": [1010.0, 109.0, "Africa"],
    "Germany": [357.6, 83.2, "Europe"],
    "Australia": [7692.0, 26.0, "Australia/Oceania"],
    "Mexico": [1964.0, 129.0, "North America"]
}


# --- ДОПОМІЖНА ФУНКЦІЯ ДЛЯ ВИВЕДЕННЯ ---
def display_countries(data, title):
    """Виводить дані словника згідно з ключем."""
    print(f"\n--- {title} ---")
    if not data:
        print("Словник порожній.")
        return

    for name in data:
        area, population, continent = data[name]
        print(f"**{name}**: Площа: {area} тис. км², Населення: {population} млн, Частина світу: {continent}")
    print("---------------------------------")


# --- ГОЛОВНЕ МЕНЮ ПРОГРАМИ ---
while True:
    print("\n" + "=" * 30)
    print("🌍 МЕНЮ РОБОТИ ЗІ СЛОВНИКОМ")
    print("=" * 30)
    print("1: Вивести всі країни")
    print("2: Додати країну")
    print("3: Видалити країну")
    print("4: Вивести сортовані назви")
    print("5: Визначити країни Азії/Африки")
    print("0: Вихід")
    print("-" * 30)

    try:
        choice = input("Ваш вибір (0-5): ").strip()

        if choice == '1':
            # 1. Виведення всіх значень словника
            display_countries(countries, "ПОВНИЙ СПИСОК КРАЇН")

        elif choice == '2':
            # 2. Додавання нового запису
            print("\n--- ДОДАВАННЯ КРАЇНИ ---")
            name = input("Назва країни: ").strip().title()

            if name in countries:
                print(f"❌ Країна **{name}** вже є.")
                continue

            # Обробка винятків при введенні числових даних
            try:
                area = float(input("Площа (тис. км²): "))
                population = float(input("Населення (млн): "))
                continent = input("Частина світу: ").strip().title()

                if area < 0 or population < 0:
                    raise ValueError("Площа/Населення не можуть бути від'ємними.")

                countries[name] = [area, population, continent]
                print(f"✅ Країна **{name}** додана.")
            except ValueError:
                print("❌ Некоректне числове значення для площі або населення.")

        elif choice == '3':
            # 3. Видалення запису з обробкою винятків (KeyError)
            name_to_delete = input("Введіть назву країни для видалення: ").strip().title()
            try:
                del countries[name_to_delete]
                print(f"✅ Країна **{name_to_delete}** видалена.")
            except KeyError:
                print(f"❌ Помилка: Країни **{name_to_delete}** немає у словнику.")

        elif choice == '4':
            # 4. Перегляд за відсортованими ключами
            sorted_countries = {}
            for name in sorted(countries.keys()):
                sorted_countries[name] = countries[name]

            display_countries(sorted_countries, "КРАЇНИ, ВІДСОРТОВАНІ ЗА НАЗВОЮ")

        elif choice == '5':
            # 5. Розв'язання завдання (Африка або Азія)
            target_countries = []
            target_continents = {"Africa", "Asia"}

            for name, info in countries.items():
                if info[2] in target_continents:  # info[2] - це частина світу
                    target_countries.append(name)

            print("\n--- КРАЇНИ В АФРИЦІ АБО АЗІЇ ---")
            if target_countries:
                print(f"Знайдено країн: **{len(target_countries)}**")
                print(f"Назви: **{', '.join(target_countries)}**")
            else:
                print("Країн в Африці або Азії не знайдено.")
            print("---------------------------------")


        elif choice == '0':
            print("\n👋 **Програма завершена.**")
            break

        else:
            print("⚠️ Неправильний вибір. Введіть число від 0 до 5.")

    except Exception as e:
        print(f"\n❌ Виникла непередбачена помилка: {e}")

    input("\nНатисніть Enter, щоб продовжити...")