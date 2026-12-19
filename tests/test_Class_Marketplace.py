import pytest

from src.Class_Marketplace import Product, Category, Smartphone, LawnGrass, BaseProduct, BaseCategory, Order


@pytest.fixture(autouse=True)
def apple():
    return "apple", "it's very good apple", 100, 10


@pytest.fixture(autouse=True)
def banana():
    return "banana", "it's very good banana", 100, 10


@pytest.fixture(autouse=True)
def category_fruits():
    return "fruits", "Здесь находятся товары которые фрукты", None


class NotAProduct:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity


def test_Product(apple, banana, capsys):
    smartphone1 = Smartphone("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5, 95.5,
                             "S23 Ultra", 256, "Серый")
    product1 = Product(*apple)
    product2 = Product(*banana)

    assert Smartphone.__name__ == "Smartphone"

    assert product1.name == "apple"
    assert product2.name == "banana"

    assert product1.description == "it's very good apple"
    assert product2.description == "it's very good banana"

    assert product1.price == 100
    assert product2.price == 100

    assert product1.quantity == 10
    assert product2.quantity == 10

    assert product1 + product2 == 2000  # __add__
    assert str(product1) == 'apple, 100руб . Остаток: 10шт'  # __str__




    with pytest.raises(TypeError):
        smartphone1 + product1

    assert product1 + product2 == 2000

    test_list = {"name": "пельмень",
                 "description": "Крутой пельмешек",
                 "price": 23,
                 "quantity": 200}
    test_product = Product.new_product(test_list)
    assert str(test_product) == "пельмень, 23руб . Остаток: 200шт"

    # product1
    invalid_product1 = Product("товар", "проверка на отрицательные числа", -1000, -5)
    captured = capsys.readouterr()

    assert captured.out.strip() == ("Smartphone(efficiency=95.5, model='S23 Ultra', memory=256, color='Серый', "
 "name='Samsung Galaxy S23 Ultra', description='256GB, Серый цвет, 200MP "
 "камера', _Product__price=180000.0, quantity=5)\n"
 'Product(name=\'apple\', description="it\'s very good apple", '
 '_Product__price=100, quantity=10)\n'
 'Product(name=\'banana\', description="it\'s very good banana", '
 '_Product__price=100, quantity=10)\n'
 "Product(name='пельмень', description='Крутой пельмешек', _Product__price=23, "
 'quantity=200)\n'
 'Цена не должна быть нулевая или отрицательная\n'
 "Product(name='товар', description='проверка на отрицательные числа', "
 '_Product__price=0, quantity=-5)')
    assert invalid_product1.price == 0
    assert invalid_product1 + product1 == 1000


    product1.price = 123
    assert product1.price == 123

    product1.price = -50
    captured = capsys.readouterr()
    assert captured.out.strip() == "Цена не должна быть нулевая или отрицательная"
    assert product1.price == 123

    class InvalidAbc(BaseProduct):
        pass

    assert InvalidAbc.__name__ == "InvalidAbc"

    with pytest.raises(TypeError):
        BaseProduct("Товар", "Описание", 100, 10)

    with pytest.raises(TypeError):
        InvalidAbc("Товар", "Описание", 100, 10)

    print(repr(smartphone1))
    captured = capsys.readouterr()
    assert captured.out.strip() == ("Smartphone(efficiency=95.5, model='S23 Ultra', memory=256, color='Серый', "
 "name='Samsung Galaxy S23 Ultra', description='256GB, Серый цвет, 200MP "
 "камера', _Product__price=180000.0, quantity=5)")

def test_Category(category_fruits, apple, banana):
    category = Category(*category_fruits)

    assert category.name == "fruits"
    assert category.description == "Здесь находятся товары которые фрукты"
    assert category.products == []

    assert category.categories_count == 1
    assert category.product_count == 0


    assert str(category) == 'fruits, количество продуктов: 0 шт.'

    product1 = Product(*apple)
    product2 = Product(*banana)

    category_add = Category("fruits", "Фрукты", [product1])
    category_add.add_product(product2)
    assert category.product_count == 2
    assert category.categories_count == 2
    assert category_add.products == ('apple, 100 руб. Остаток: 10 шт.\n'
                                     'banana, 100 руб. Остаток: 10 шт.\n')

    with pytest.raises(TypeError):
        invalid_class = NotAProduct("не товар", 100, 10)
        category.add_product("не товар")
    with pytest.raises(TypeError):
        category.add_product(invalid_class)


def test_Product_subclass(apple):
    smartphone1 = Smartphone("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5, 95.5,
                             "S23 Ultra", 256, "Серый")
    smartphone2 = Smartphone("Iphone 15", "512GB, Gray space", 210000.0, 8, 98.2, "15", 512, "Gray space")

    product1 = Product(*apple)

    assert smartphone1.name == "Samsung Galaxy S23 Ultra"
    assert smartphone1.description == "256GB, Серый цвет, 200MP камера"
    assert smartphone1.price == 180000.0
    assert smartphone1.quantity == 5
    assert smartphone1.efficiency == 95.5
    assert smartphone1.model == "S23 Ultra"
    assert smartphone1.memory == 256
    assert smartphone1.color == "Серый"

    assert smartphone1 + smartphone2 == 2580000.0
    with pytest.raises(TypeError):
        smartphone1 + product1


def test_Category_subclass(category_fruits):
    grass1 = LawnGrass("Газонная трава", "Элитная трава для газона", 500.0, 20,
                       "Россия", "7 дней", "Зеленый")

    grass2 = LawnGrass("Газонная трава 2", "Выносливая трава", 450.0, 15,
                       "США", "5 дней", "Темно-зеленый")
    category1 = Category(*category_fruits)

    assert grass1.name == "Газонная трава"
    assert grass1.description == "Элитная трава для газона"
    assert grass1.price == 500.0
    assert grass1.quantity == 20
    assert grass1.country == "Россия"
    assert grass1.germination_period == "7 дней"
    assert grass1.color == "Зеленый"

    category1.add_product(grass2)
    assert category1.product_count == 3
    assert category1.categories_count == 3



    assert grass1 + grass2 == 16750.0
    with pytest.raises(TypeError):
        grass1 + category1

def test_Order(apple):
    product1 = Product(*apple)
    order = Order(product1, 3)

    assert order.products == product1
    assert order.quantity == 3
    assert order.total_price == 300
    assert str(order) == f"Заказ: {product1}, кол-во: 3, итоговая стоимость: 300"


def test_BaseCategory():
    with pytest.raises(TypeError):
        BaseCategory()

    class InvalidCategory(BaseCategory):
        pass

    with pytest.raises(TypeError):
        InvalidCategory()



# def test_Category_in_json_file(test_json_file_products):
#     file = financier_operation(test_json_file_products)
#     category = Category(*file)
#     assert category.name == "Смартфоны"
#     assert category.description == "Смартфоны, как средство не только коммуникации, но и получение дополнительных функций для удобства жизни"
