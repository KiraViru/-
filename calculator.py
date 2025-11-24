# Проста програма-калькулятор

# Запитуємо у користувача числа
num1 = float(input("Введіть перше число: "))
num2 = float(input("Введіть друге число: "))

# Запитуємо дію
operation = input("Введіть дію (+, -, *, /): ")

# Виконуємо обчислення
if operation == "+":
    result = num1 + num2
    print("Результат:", result)

elif operation == "-":
    result = num1 - num2
    print("Результат:", result)

elif operation == "*":
    result = num1 * num2
    print("Результат:", result)

elif operation == "/":
    if num2 == 0:
        print("Помилка: не можна ділити на 0!")
    else:
        result = num1 / num2
        print("Результат:", result)

else:
    print("Помилка: невідома операція!")
