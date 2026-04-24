class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance 

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
        else:
            print("Сума поповнення має бути додатною!")

    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            return True
        print(f"Помилка операції для {self.owner}: Недостатньо коштів або некоректна сума!")
        return False

    def __str__(self):
        return f"{self.owner}: {self.balance} грн"

users = [
    BankAccount("Oleksandr", 100), 
    BankAccount("Sofia", 50), 
    BankAccount("Barni", 300)
]

for u in users:
    u.deposit(50)
    u.withdraw(20)
    print(u)