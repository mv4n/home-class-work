class BankAccount:
    currency_rates = {
        "UAH": 1.0,
        "USD": 36.9,
        "EUR": 39.5,
        "GBP": 46.2
    }

    def __init__(self, client_name, balance, currency):
        self.client_name = client_name
        self.balance = balance
        self.currency = currency
        self.check_currency(currency)

    def info(self):
        print(f"Клієнт: {self.client_name}")
        print(f"Баланс: {self.balance:.2f} {self.currency}")

    def check_currency(self, currency):
        if currency not in self.currency_rates:
            raise ValueError(f"Валюта '{currency}' невідома!")

    @classmethod
    def convert(cls, amount, from_currency, to_currency):
        if from_currency not in cls.currency_rates or to_currency not in cls.currency_rates:
            raise ValueError("Одна з валют невідома!")
        amount_in_uah = amount * cls.currency_rates[from_currency]
        return amount_in_uah / cls.currency_rates[to_currency]

    def change_currency(self, new_currency):
        self.check_currency(new_currency)
        self.balance = self.convert(self.balance, self.currency, new_currency)
        self.currency = new_currency
        print(f"Валюта рахунку змінена на {self.currency}")

    def deposit(self, amount):
        if amount <= 0:
            print("Сума поповнення повинна бути більшою за 0")
            return
        self.balance += amount
        print(f"Баланс поповнено на {amount:.2f} {self.currency}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Сума зняття повинна бути більшою за 0")
            return
        if amount > self.balance:
            print("Недостатньо коштів для зняття")
            return
        self.balance -= amount
        print(f"З рахунку знято {amount:.2f} {self.currency}")


acc = BankAccount("Захар", 1000, "UAH")
acc.info()
acc.deposit(500)
acc.withdraw(200)
acc.change_currency("USD")
acc.info()
usd_amount = BankAccount.convert(1000, "UAH", "USD")
print(f"1000 UAH = {usd_amount:.2f} USD")
