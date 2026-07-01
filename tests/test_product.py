import pytest

from src.product import Product

@pytest.fixture
def product1():
    return Product("Iphone 15", "512GB, Gray space", 210000.0, 8)


@pytest.fixture
def product2():
    return Product("Samsung A56", "256GB, Blue", 50000.0, 8)


#@pytest.fixture
#def product3():
    #return Smartphone("Xiaomi Note 15", "Good Phone", 20990, 12, "good", "Hello 12", "256GB", "Black")


#@pytest.fixture
#def product4():
    #return LawnGrass("Flower", "Very Good", 1200, 4, "Russia", "aaa", "Pink")


def test_init(product1):
    assert product1.name == "Iphone 15"
    assert product1.description == "512GB, Gray space"
    assert product1.price == 210000.0
    assert product1.quantity == 8


#def test_str_method(product1):
    #assert product1.__str__() == "Iphone 15, 210000.0 руб. Остаток: 8 шт."


#def test_add_method(product1, product2):
    #assert product1 + product2 == 2080000


#def test_add_method_error(product1, product4):
    #with pytest.raises(TypeError):
        #product1 + product4


#def test_init_lawnGrass(product4):
    #assert product4.country == "Russia"
    #assert product4.germination_period == "aaa"
    #assert product4.color == "Pink"


#def test_init_smartphone(product3):
    #assert product3.efficiency == "good"
    #assert product3.model == "Hello 12"
    #assert product3.memory == "256GB"
   # assert product3.color == "Black"


#def test_mixinLog(product3):
    #assert product3.__repr__() == "Продукт1, Xiaomi Note 15, Good Phone, 20990, 12"