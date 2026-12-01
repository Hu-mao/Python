
import json


class LoggingMixin:
    def log(self, message):
        print(f"[LOG] {message}")


class JsonMixin:
    def to_json(self):
        return json.dumps(
            {
                "name": self.name,
                "price": self.price
            },
            ensure_ascii=False,
            indent=4
        )


class DiscountMixin:
    def apply_discount(self, percent):
        if not 0 <= percent <= 100:
            raise ValueError("Знижка повинна бути від 0 до 100%")

        self.price = round(
            self.price * (1 - percent / 100), 2
        )

        return self.price



class Product:
    def __init__(self, name, price):
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")

        self.name = name
        self.price = price


class ProductManager(
    Product,
    LoggingMixin,
    JsonMixin,
    DiscountMixin
):
    pass


if __name__ == "__main__":

    product = ProductManager("Ноутбук", 1000)

    product.log(f"Створено товар: {product.name}")

    print("\nІнформація про товар:")
    print("Назва:", product.name)
    print("Ціна:", product.price, "грн")

    discounted_price = product.apply_discount(15)

    print("\nПісля застосування знижки 15%:")
    print("Нова ціна:", discounted_price, "грн")


    print("\nТовар у форматі JSON:")
    print(product.to_json())

    print("\nПорядок пошуку методів (MRO):")

    for cls in ProductManager.mro():
        print(cls.__name__)
