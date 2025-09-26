from main import Product, Category

def test_product_creation():
    product = Product("Телефон","Сматфон", 50000.0, 10)
    assert product.name == "Телефон"
    assert product.price == 50000.0

def test_category_creation():
    product = Product("Телефон","Смартфон",50000.0, 10)
    category = Category("Электроника","Техника",[product])
    assert category.name == "Электроника"
    assert len(category.products) == 1
