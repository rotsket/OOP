from abc import ABC, abstractmethod


class BaseProduct(ABC):
    @abstractmethod
    def __init__(self, name, description, price, quantity):
        pass

    @classmethod
    @abstractmethod
    def new_product(cls, product_data):
        pass

    @property
    @abstractmethod
    def price(self):
        pass

    @price.setter
    @abstractmethod
    def price(self, value):
        pass

    @abstractmethod
    def __str__(self):
        pass

    @abstractmethod
    def __add__(self, other):
        pass

class MixinClass():
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        print(repr(self))
    def __repr__(self):
        inheritance = []
        for k, v in self.__dict__.items():
            inheritance.append(f"{k}={repr(v)}")
        return f"{self.__class__.__name__}({', '.join(inheritance)})"


class Product(MixinClass, BaseProduct):
    name: str
    description: str
    price: float | int
    quantity: int

    def __init__(self, name, description, price, quantity):
        self.name = name
        self.description = description
        self.__price = 0
        self.price = price
        self.quantity = quantity
        super().__init__(name, description, price, quantity)
        if self.quantity <= 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")

    @classmethod
    def new_product(cls, product_data):
        return cls(
            product_data["name"],
            product_data["description"],
            product_data["price"],
            product_data["quantity"]
        )

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        else:
            self.__price = value

    def __str__(self):
        return f"{self.name}, {self.price}руб . Остаток: {self.quantity}шт"

    def __add__(self, other):
        if type(other) is not type(self):
            raise TypeError
        else:
            return self.price * self.quantity + other.price * other.quantity


class Smartphone(Product):
    efficiency: float
    model: str
    memory: int
    color: str

    def __init__(self, name, description, price, quantity, efficiency, model, memory, color):
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color
        super().__init__(name, description, price, quantity)


class LawnGrass(Product):
    country: str
    germination_period: int
    color: str

    def __init__(self, name, description, price, quantity, country, germination_period, color):
        self.country = country
        self.germination_period = germination_period
        self.color = color
        super().__init__(name, description, price, quantity)


class BaseCategory(ABC):
    @property
    @abstractmethod
    def products(self):
        pass


class Category(BaseCategory):
    name: str
    description: str
    __products: list | None = None

    categories_count: int = 0
    product_count: int = 0

    def __init__(self, name, description, products):
        self.name = name
        self.description = description
        self.__products = products if products else []

        Category.categories_count += 1
        Category.product_count += len(self.__products) if self.__products else 0

    def add_product(self, product):
        if isinstance(product, Product):
            self.__products.append(product)
            Category.product_count += 1
        else:
            raise TypeError

    @property
    def products(self):
        product_str = "" if self.__products else []
        for product in self.__products:
            product_str += f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n"
        return product_str

    def middle_price(self):
        try:
            summ_products = sum([x.price for x in self.__products])
            len_products = len(self.__products)
            return round(summ_products / len_products, 2)
        except ZeroDivisionError:
            print("На ноль делить нельзя")
            return 0
        except TypeError:
            print(f"Объект  пуст: {self.__products}")
            return 0


    def __str__(self):
        summary_products = sum(products.quantity for products in self.__products)
        return f"{self.name}, количество продуктов: {summary_products} шт."


class Order(BaseCategory):
    products : list | str | None
    def __init__(self, products, quantity):
        self.__products = products
        self.quantity = quantity
        self.total_price = products.price * quantity


    @property
    def products(self):
        return self.__products

    def __str__(self):
        return f"Заказ: {self.products}, кол-во: {self.quantity}, итоговая стоимость: {self.total_price}"




# if __name__ == "__main__":
#     grass1 = LawnGrass("Газонная трава", "Элитная трава для газона", 500.0, 0, "Россия", "7 дней", "Зеленый")
#     test_list = {"name":"пельмень",
#                  "description":"Крутой пельмешек",
#                  "price":23,
#                  "quantity":200 }
#     product1 = Product.new_product(test_list)
#     product1.price = 21
#     print(repr(grass1))