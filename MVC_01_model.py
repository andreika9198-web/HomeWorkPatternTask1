import json
class ShoesModel:
    all_client = []

    def __init__(self,name_client):
        self.__basket = []
        self.__name_client = name_client
        ShoesModel.all_client.append({self.__name_client: self.__basket})

    @property
    def basket(self):
        """Метод возвращает списка покупок"""
        return self.__basket

    @property
    def name_client(self):
        """Метод возвращает имя покупателя"""
        return self.__name_client

    def add_shoes(self,shoe_type,type_of_shoe,color,price,manufacturer,size):
        """Метод для добавления покупки"""
        if price <= 0:
            raise ValueError("Цена не может быть отрицательной или нулевой")

        if size < 20 or size > 50:
            raise ValueError("Размер обуви должен быть от 20 до 50")


            # Бизнес-правило: нельзя добавить больше 10 пар за раз
        if len(self.__basket) >= 10:
            raise ValueError("Корзина переполнена")
        data = {
            'shoe_type': shoe_type,
            'type_of_shoe': type_of_shoe,
            'color': color,
            'price': price,
            'manufacturer': manufacturer,
            'size': size
        }
        self.__basket.append(data)


    def calculate_total_price(self):
        """Метод для расчета суммы покупки"""
        total_price= 0
        for item in self.__basket:
            total_price += item['price']
        return total_price

    def clear_basket(self):
        """Очистить корзину"""
        self.__basket.clear()

    def remove_shoe(self, index):
        """Удалить обувь из корзины по индексу"""
        if 0 <= index < len(self.__basket):
            removed = self.__basket.pop(index)
            return removed
        raise IndexError("Неверный индекс")

    def get_basket_info(self):
        """Получить информацию о корзине"""
        return {
            'client': self.__name_client,
            'items_count': len(self.__basket),
            'total_price': self.calculate_total_price(),
            'items': self.__basket
        }