from MVC_01_model import ShoesModel

class ShoesController:

    def __init__(self, name_client):
        self.model = ShoesModel(name_client)

    @staticmethod
    def get_default_action():
        """Добро пожаловать на главную страницу"""
        return 'Добро пожаловать на главную страницу'

    def get_shoes_auth(self, user_role='guest'):
        """Получить корзину с проверкой прав доступа"""
        if user_role == 'guest':
            return 'Forbidden'
        if self.model.basket:
            return self.model.basket
        return None

    def get_total_price(self):
        """Рассчитать общую сумму покупки"""
        return self.model.calculate_total_price()

    def add_shoes(self, shoe_type, type_of_shoe, color, price, manufacturer, size, user_role='guest'):
        """Добавить обувь в корзину"""
        if user_role == 'guest':
            return 'Forbidden'
        if not isinstance(size, int):
            return False
        if not isinstance(price, int):
            return False
        if not isinstance(shoe_type, str) or not shoe_type.strip():
            return False
        if not isinstance(type_of_shoe, str) or not type_of_shoe.strip():
            return False
        if not isinstance(color, str) or not color.strip():
            return False
        if not isinstance(manufacturer, str) or not manufacturer.strip():
            return False
        try:
            self.model.add_shoes(shoe_type, type_of_shoe, color, price, manufacturer, size)
            return True
        except ValueError as e:
            return str(e)

    def clear_basket(self):
        """Очистить корзину"""
        self.model.clear_basket()

    def remove_shoe(self, index):
        """Удалить обувь из корзины по индексу"""
        return self.model.remove_shoe(index)

    def get_basket_info(self):
        """Получить информацию о корзине"""
        return self.model.get_basket_info()