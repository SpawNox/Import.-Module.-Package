def calculate_salary(name):
    salary = {
        'Олег': 150000,
        'Тимур': 70000,
        'Дмитрий': 55000,
        'Денис': 48000,
        'Роман': 1000000
    }
    print(f'Функция {calculate_salary.__name__} из модуля {__name__} считает зарплату для указанного работника')
    return salary[name]