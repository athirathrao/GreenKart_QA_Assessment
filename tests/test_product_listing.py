import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.fixture

def driver():
    browser=webdriver.Chrome()
    browser.maximize_window()
    browser.get("https://rahulshettyacademy.com/seleniumPractise/#/")
    browser.implicitly_wait(10)

    yield browser
    browser.quit()



#TC_PL_002
# Objective: Verify that every product has a quantity selector, plus and minus buttons, and a default quantity of 1.
def test_default_quantity(driver):

    products=driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")
    assert len(products)>0, "no products found"

    for product in products:
        name=product.find_element(By.CLASS_NAME,"product-name").text
        quantity=product.find_element(By.CLASS_NAME, "quantity")
        plus=product.find_element(By.CLASS_NAME, "increment")
        minus=product.find_element(By.CLASS_NAME, "decrement")

        assert quantity.is_displayed()
        assert plus.is_displayed()
        assert minus.is_displayed()

        assert quantity.get_attribute("value")=="1",(f"incorrect default quantity for {name}")

        print(f"{name}: default quantity verified")




#TC_PL_003
# Objective: Verify that the product quantity increases by exactly 1 whenever the plus (+) button is clicked.


def test_increase_quantity(driver):

    product=driver.find_element(By.CSS_SELECTOR,".products .product:not(.loading)")

    name=product.find_element(By.CLASS_NAME, "product-name").text
    quantity=product.find_element(By.CLASS_NAME, "quantity")
    plus=product.find_element(By.CLASS_NAME, "increment")

    assert quantity.get_attribute("value")=="1"

    plus.click()
    assert quantity.get_attribute("value")=="2"

    plus.click()
    assert quantity.get_attribute("value")=="3"
    print(f"{name}: Quantity increased successfully")


# TC_PL_006
# Objective: Verify that multiple different products can be added to the cart without replacing previously added products.


def test_add_multiple_products(driver):

    products = driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")

    expected_products = ["Brocolli - 1 Kg","Cauliflower - 1 Kg","Cucumber - 1 Kg"]

    # Add three different products
    for product in products:

        name = product.find_element(By.CLASS_NAME, "product-name").text

        if name in expected_products:

            add_button = product.find_element(By.CSS_SELECTOR, ".product-action button")

            add_button.click()

            print(f"{name} added to cart")

    # Open the cart
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    # Locate product names inside the cart
    cart_products = driver.find_elements(By.CSS_SELECTOR, ".cart-preview .cart-item .product-name")

    actual_products = []

    for product in cart_products:
        actual_products.append(product.text)

    print("Expected products:", expected_products)
    print("Actual products:", actual_products)

    # Validate cart products
    assert len(actual_products) == 3

    assert sorted(actual_products) == sorted(expected_products)





def test_cart_quantity(driver):

    products = driver.find_elements(By.CSS_SELECTOR, ".products .product:not(.loading)")

    expected_quantities = {"Brocolli - 1 Kg": 3,"Cucumber - 1 Kg": 2}

    for product in products:

        name = product.find_element(By.CLASS_NAME, "product-name").text

        if name in expected_quantities:

            plus = product.find_element(By.CLASS_NAME, "increment")

            for i in range(expected_quantities[name] - 1):
                plus.click()

            add_button = product.find_element(By.CSS_SELECTOR, ".product-action button")

            add_button.click()

    # Open the cart
    driver.find_element(By.CLASS_NAME, "cart-icon").click()

    # Locate cart items
    cart_items = driver.find_elements(By.CSS_SELECTOR, ".cart-preview .cart-item")

    actual_quantities = {}

    for item in cart_items:

        name = item.find_element(By.CLASS_NAME, "product-name").text

        quantity = item.find_element(By.CLASS_NAME, "quantity").text

        quantity = int(quantity.split()[0])

        actual_quantities[name] = quantity

    print("Expected quantities:", expected_quantities)
    print("Actual quantities:", actual_quantities)

    assert actual_quantities == expected_quantities