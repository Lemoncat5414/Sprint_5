from random import randint

class Person:
    user_name = 'Екатерина'
    email = f'kulis@mail.ru'
    password = f'12347Qwe'

class RandomData:
    user_name = 'Тест'
    email = f'test{randint(0, 999)}@mail.ru'
    password = f'{randint(1000, 9999)}Qwe' #