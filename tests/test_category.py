import pytest

from src.category import Category
from src.product import Product
from tests.test_product import product1


@pytest.fixture
def product():
    return Product("Iphone 15", "512GB, Gray space", 210000.0, 8)


@pytest.fixture
def category(product):
    return Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
        [product],
    )


def test_init(category, product):
    assert category.name == "Смартфоны"
    assert (
        category.description
        == "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни"
    )


def test_count(category):
    assert category.product_count == 2
    assert category.category_count == 2


#def test_get_count_product(category):
    #assert category.get_count_product() == 8


#def test_str_method(category):
    #assert category.__str__() == "Смартфоны, Количество продуктов: 8 шт."


#def test_add_product(category, product):
   # category.add_product(product)

    # Проверяем через геттер
   # products = category.get_products()
    #assert len(products) == 2
   # assert product in products


#def test_add_product_error(category):
    #category.add_product("fdfs")
    #products = category.get_products()

    #assert len(products) == 1