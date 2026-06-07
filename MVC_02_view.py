from MVC_03_controller import ShoesController

class ShoesView:

    def __init__(self, controller: ShoesController):
        self.controller = controller

    def display_default_action(self):
        print(f'{self.controller.get_default_action()}')

    def display_shoes_auth(self, user_role='guest'):
        result = self.controller.get_shoes_auth(user_role)
        if result == 'Forbidden':
            print(result)
        elif result:
            for items in result:
                print(f"""
тип обуви - {items['shoe_type']}
вид обуви - {items['type_of_shoe']}
цвет - {items['color']}
цена - {items['price']}
производитель - {items['manufacturer']}
размер - {items['size']}
""")
        else:
            print(f'Нет данных')

    def display_add_shoe(self, shoe_type, type_of_shoe, color, price, manufacturer, size, user_role='guest'):
        """Отобразить форму добавления обуви"""
        result = self.controller.add_shoes(shoe_type, type_of_shoe, color, price, manufacturer, size, user_role)
        if result == 'Forbidden':
            print(result)
        elif result is False:
            print('Ошибка ввода данных')
        elif result is True:
            print('Товар успешно добавлен в корзину!')
        else:
            print(f'Ошибка: {result}')

    def display_total_price(self):
        """Отобразить общую сумму корзины"""
        total = self.controller.get_total_price()
        print(f'Общая сумма корзины: {total} руб.')

    def display_clear_basket(self, user_role='guest'):
        """Очистить корзину"""
        if user_role == 'guest':
            print('Forbidden')
        else:
            self.controller.clear_basket()
            print('Корзина успешно очищена!')

    def run_interactive_menu(self):
        """Интерактивное меню для пользователя"""
        while True:
            print("\n" + "=" * 40)
            print("1. Показать корзину")
            print("2. Добавить обувь")
            print("3. Показать общую сумму")
            print("4. Очистить корзину")
            print("5. Выйти")
            print("=" * 40)

            choice = input("Выберите действие: ")

            if choice == '1':
                self.display_shoes_auth('staff')
            elif choice == '2':
                self._input_add_shoe()
            elif choice == '3':
                self.display_total_price()
            elif choice == '4':
                self.display_clear_basket('staff')
            elif choice == '5':
                print("До свидания!")
                break

    def _input_add_shoe(self):
        """Ввод данных для добавления обуви"""
        print("\n--- Добавление обуви ---")
        shoe_type = input("Тип обуви: ")
        type_of_shoe = input("Вид обуви: ")
        color = input("Цвет: ")
        price = int(input("Цена: "))
        manufacturer = input("Производитель: ")
        size = int(input("Размер (20-50): "))
        self.display_add_shoe(shoe_type, type_of_shoe, color, price, manufacturer, size, 'staff')