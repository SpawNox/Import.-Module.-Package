import locale
from art import tprint
from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime

locale.setlocale(locale.LC_TIME, 'Russian_Russia.1251')

if __name__ == '__main__':
    now_date = datetime.now().strftime("%d.%m.%Y")
    print(f'Сегодня в нашем городе {now_date}')
    name_employee = get_employees()
    salary = calculate_salary(name_employee)
    print(f'Работник {name_employee} получает в месяц')
    tprint(str(salary), font='bulbhead')
