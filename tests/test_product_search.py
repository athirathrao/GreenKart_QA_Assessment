# FIRST TEST CASE WITH PYTEST

from selenium import webdriver 
from selenium.webdriver.common.by import By
import pytest

@pytest.fixture

def driver():
    browser=webdriver.Chrome()
    browser.maximize_window()
    browser.get("https://rahulshettyacademy.com/seleniumPractise/#/")
    browser.implicitly_wait(10)

    yield browser
    browser.quit()


# TC_PS_001 - Verify search field availability

def test_search_field_availability(driver):
    search=driver.find_element(By.CLASS_NAME, "search-keyword")
    assert search.is_displayed()
    assert search.is_enabled()
    search.send_keys("b")
    assert search.get_attribute("value")=="b"



# 2nd test case (TC_PS_002)-Search using full product name

#function to check search results

from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException


# Function to check search results

def check_products(driver):

    try:
        products = driver.find_elements(By.CLASS_NAME, "product-name")
        product_names = []

        for product in products:
            if product.is_displayed():
                name = product.text.strip()

                if name != "":
                    product_names.append(name)

        print("Actual products:", product_names)

        if product_names == ["Brocolli - 1 Kg"]:
            return product_names

        return False

    except StaleElementReferenceException:
        return False


# TC_PS_002 - Search using full product name

def test_full_product_name(driver):

    search = driver.find_element(By.CLASS_NAME, "search-keyword")

    search.send_keys("Brocolli")

    product_names = WebDriverWait(driver, 10).until(check_products)

    assert len(product_names) == 1

    assert product_names[0] == "Brocolli - 1 Kg"



# TC_PS_004 (Multiple matching products)

# Function to check multiple matching products

def check_multiple_products(driver):
    try:
        products=driver.find_elements(By.CLASS_NAME,"product-name")
        product_names=[]
        for product in products:
            if product.is_displayed():
                name=product.text.strip()
                if name !="":
                    product_names.append(name)  
        expected_products=[ "Cucumber - 1 Kg","Raspberry - 1/4 Kg","Strawberry - 1/4 Kg"]
        print("actual products", product_names)
        if sorted(product_names)==sorted(expected_products):
            return product_names
        return False
    except StaleElementReferenceException:
        return False

#Search returning multiple matching products

def test_multiple_matching_products(driver):
    search=driver.find_element(By.CLASS_NAME, "search-keyword")
    search.send_keys("ber")
    product_names=WebDriverWait(driver,10).until(check_multiple_products)
    assert len(product_names)==3
    for name in product_names:
        assert "ber" in name.lower()


# TC_PS_007 - Search keyword replacement
from selenium.webdriver.common.keys import Keys

# Function to check Tomato search results

def check_tomato(driver):
    try:
        products=driver.find_elements(By.CLASS_NAME, "product-name")
        product_names=[]
        for product in products:
            if product.is_displayed():
                name=product.text.strip()
                if name != "":
                    product_names.append(name)
        print("actual products", product_names)
        if product_names==["Tomato - 1 Kg"]:
            return product_names
        return False
    except StaleElementReferenceException:
        return False

# Search keyword replacement

def test_keyword_replacement(driver):
    search=driver.find_element(By.CLASS_NAME, "search-keyword")
    search.send_keys("brocolli")
    product_names=WebDriverWait(driver, 10).until(check_products)
    assert product_names==["Brocolli - 1 Kg"]

    #clear previous word brocolli
    search.send_keys(Keys.CONTROL, "a")
    search.send_keys(Keys.BACK_SPACE)

    #tomato

    search.send_keys("Tomato")
    product_names=WebDriverWait(driver,10).until(check_tomato)

    assert product_names == ["Tomato - 1 Kg"]




#TC_PS_013 - Search for a nonexistent product

# Function to check no search results

def check_no_products(driver):
    try:
        products=driver.find_elements(By.CLASS_NAME, "product-name")
        product_names=[]

        for product in products:
            if product.is_displayed():
                name=product.text.strip()
                if name!="":
                    product_names.append(name)

        page_text=driver.find_element(By.TAG_NAME, "body").text
        message="Sorry, no products matched your search!"
        print("actual products",product_names)

        if len(product_names)==0 and message in page_text:
            return True
        return False
    except StaleElementReferenceException:
        return False

# TC_PS_013 - Search for a nonexistent product


def test_nonexistent(driver):
    search=driver.find_element(By.CLASS_NAME, "search-keyword")
    search.send_keys("xyzabc")
    result=WebDriverWait(driver,10).until(check_no_products)
    assert result ==True




# TC_PS_009 - Verify clearing the search and searching again


# function to get all products catalog


# Function to retrieve all visible product names

def get_all_products(driver):

    try:
        products = driver.find_elements(By.CLASS_NAME, "product-name")

        product_names = []

        for product in products:
            if product.is_displayed():
                name = product.text.strip()

                if name != "":
                    product_names.append(name)

        return product_names

    except StaleElementReferenceException:
        return False


# TC_PS_009 - Clear search and search again

def test_clear_and_search_again(driver):

    # Store the original product catalogue
    original_products = WebDriverWait(driver, 10).until(get_all_products)

    print("Original product count:", len(original_products))

    # Search for Brocolli
    search = driver.find_element(By.CLASS_NAME, "search-keyword")

    search.send_keys("Brocolli")

    product_names = WebDriverWait(driver, 10).until(check_products)

    assert product_names == ["Brocolli - 1 Kg"]

    # Clear the search field
    search.send_keys(Keys.CONTROL, "a")
    search.send_keys(Keys.BACKSPACE)

    assert search.get_attribute("value") == ""

    # Check whether the original catalogue is restored
    def check_restored_products(driver):

        current_products = get_all_products(driver)

        if current_products:
            if sorted(current_products) == sorted(original_products):
                return current_products

        return False

    restored_products = WebDriverWait(driver, 10).until(
        check_restored_products
    )

    assert sorted(restored_products) == sorted(original_products)

    print("Restored product count:", len(restored_products))

    # Search again using Tomato
    search.send_keys("Tomato")

    product_names = WebDriverWait(driver, 10).until(check_tomato)

    assert product_names == ["Tomato - 1 Kg"]
