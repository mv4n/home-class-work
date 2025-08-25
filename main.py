# Завдання 1
# class Cart:
#     def __init__(self, client):
#         self.client = client
#         self.items = []
#
#     def add_item(self, item):
#         self.items.append(item)
#         print(f'"{item}" додано до кошика {self.client}.')
#
#     def remove_item(self, item):
#         if item in self.items:
#             self.items.remove(item)
#             print(f'"{item}" видалено з кошика {self.client}.')
#         else:
#             print(f'"{item}" немає у кошику {self.client}.')
#
#     def show_cart(self):
#         print(f'Кошик клієнта {self.client}:')
#         if self.items:
#             for i, item in enumerate(self.items, 1):
#                 print(f'{i}. {item}')
#         else:
#             print('Кошик порожній.')
#
# cart1 = Cart("Іван")
# cart1.add_item("Яблуко")
# cart1.add_item("Молоко")
# cart1.show_cart()
# cart1.remove_item("Яблуко")
# cart1.show_cart()
# cart1.remove_item("Хліб")


# Завдання 2
# class Phone:
#     def __init__(self, number, battery_level=100):
#         self.number = number
#         self.battery_level = battery_level
#
#     def use_battery(self, percent):
#         if percent < 0:
#             print("Неможливо зменшити заряд на від'ємне значення.")
#             return
#
#         self.battery_level -= percent
#         if self.battery_level < 0:
#             self.battery_level = 0
#
#         print(f"Заряд зменшено на {percent}%. Поточний заряд: {self.battery_level}%")
#
#         if self.battery_level < 20:
#             print("Увага! Заряд батареї менше 20%!")
#
#     def show_info(self):
#         print(f"Телефон номер: {self.number}")
#         print(f"Рівень заряду батареї: {self.battery_level}%")
#
# phone1 = Phone("067-123-45-67")
# phone1.show_info()
# phone1.use_battery(30)
# phone1.use_battery(55)
# phone1.show_info()
