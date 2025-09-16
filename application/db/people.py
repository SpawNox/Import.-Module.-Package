import random

def get_employees():
    print(f'Функция {get_employees.__name__} из модуля {__name__} позволяет получить случайное имя работника организации')
    names = ['Олег', 'Тимур', 'Дмитрий', 'Денис', 'Роман']
    return random.choice(names)