
from datetime import datetime

from application.salary import *
from application.db.people import *


if __name__ == '__main__':
    print("Программа «Бухгалтерия»")
    print("Текущая дата:", datetime.now().strftime("%d.%m.%Y"))

    calculate_salary()
    get_employees()
