
import random
import os


class BankAccount:
    def __init__(self, first_name, last_name, ID_no, balance=1000):
        self.first_name = first_name
        self.last_name = last_name
        self.ID_no = ID_no
        self.balance = balance
        self.account_number = self.generate_account_number()
        self.create_account()

    def generate_account_number(self):
        acc_number = random.randint(10_000_000, 100_000_000)
        return acc_number

    def create_account(self):
        if not os.path.exists(rf'E:/python_sayad/{self.ID_no}.txt'):
            with open(rf'E:/python_sayad/{self.ID_no}.txt', 'w') as file:
                file.write(f'First Name: {self.first_name}\nLast Name: {self.last_name}\nID Number: {self.ID_no}\nAccount Number: {self.account_number}\nBalance: {self.balance}')

    def deposit(self, ID_number, amount):
        if os.path.exists(rf'E:/python_sayad/{ID_number}.txt'):
            with open(rf'E:/python_sayad/{ID_number}.txt') as f:
                info = f.read().splitlines()
                balance_info = info[-1].split()
                balance = float(balance_info[-1])
                balance += amount
                balance_info[-1] = str(balance)
                new_bl = ' '.join(balance_info)
                info[-1] = new_bl
                final = '\n'.join(info)
        
        with open(rf'E:/python_sayad/{ID_number}.txt', 'w') as file:
            file.write(final)