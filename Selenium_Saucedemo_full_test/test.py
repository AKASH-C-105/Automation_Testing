from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import openpyxl
import pytest
import time


workbook = openpyxl.load_workbook(r"docs\Sample.xlsx")

login_sheet = workbook["Login"]
customer_sheet = workbook["Customer"]

login_data , customer_data = [] , []

for r in range(2,login_sheet.max_row+1):
    login_data.append((login_sheet.cell(r,1).value , login_sheet.cell(r,2).value))
    customer_data.append((customer_sheet.cell(r,1).value , customer_sheet.cell(r,2).value , customer_sheet.cell(r,3).value))

workbook.close()

class Test:
    def __init__(self):
        self.driver = webdriver.Edge()
        self.wait = WebDriverWait(self.driver,10)

        self.driver.get("https://www.saucedemo.com/")
        self.driver.maximize_window()

    def login(self , u_n , ps):
        self.driver.find_element(By.ID,"user-name").send_keys(u_n)
        self.driver.find_element(By.ID,"password").send_keys(ps)
        self.wait.until(EC.element_to_be_clickable((By.ID,"login-button"))).click()

    def add_to_cart(self):
        self.wait.until(EC.presence_of_element_located((By.NAME,"add-to-cart-sauce-labs-backpack"))).click()
        self.driver.find_element(By.NAME,"add-to-cart-sauce-labs-bike-light").click()
        self.driver.find_element(By.NAME,"add-to-cart-sauce-labs-onesie").click()
    
    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"shopping_cart_link"))).click()
    
    def checkout(self):
        self.wait.until(EC.element_to_be_clickable((By.ID,"checkout"))).click()
    
    def user_det(self, f_name , l_name , zipcode):
        self.wait.until(EC.presence_of_element_located((By.NAME,"firstName"))).send_keys(f_name or "")
        self.driver.find_element(By.NAME,"lastName").send_keys(l_name or "")
        self.driver.find_element(By.ID,"postal-code").send_keys(str(zipcode) if zipcode is not None else "")
        self.wait.until(EC.element_to_be_clickable((By.ID,"continue"))).click()
            
    
    def finish(self):
        self.wait.until(EC.element_to_be_clickable((By.ID,"finish"))).click()
            
    def back(self):
        self.wait.until(EC.element_to_be_clickable((By.ID,"back-to-products"))).click()
    
    def logout(self):
        self.driver.find_element(By.ID,"react-burger-menu-btn").click()
        self.wait.until(EC.element_to_be_clickable((By.ID,"logout_sidebar_link"))).click()
    
@pytest.mark.parametrize(
    "Username,Password",
    login_data
)
def test_login(Username,Password):
    try :
        t = Test()
        t.login(Username,Password)
        if "inventory.html" in t.driver.current_url:
            print(Username , " -> Login Successfull")
        else:
            print(t.driver.find_element(By.XPATH,'//*[@id="login_button_container"]/div/form/div[3]/h3').text)

    except Exception as e:
        print(e)
    finally:
        t.driver.quit()

@pytest.mark.parametrize(
    "F_N,L_N,Z_C",
    customer_data
)
def test_customer(F_N,L_N,Z_C):
    try:
        t = Test()

        t.login("standard_user","secret_sauce")

        t.add_to_cart()
        time.sleep(1)

        t.open_cart()
        assert "cart.html" in t.driver.current_url
        time.sleep(1)

        t.checkout()
        assert "checkout-step-one.html" in t.driver.current_url
        time.sleep(1)

        t.user_det(F_N,L_N,Z_C)
        if "checkout-step-two.html" in t.driver.current_url:
            print("User details entered Successfull")
        else:
            error = t.driver.find_element(By.XPATH,'//*[@id="checkout_info_container"]/div/form/div[1]/div[4]/h3').text
            print(error)
            t.quit()
            return

        t.finish()
        sm = t.driver.find_element(By.CLASS_NAME,"complete-header").text
        assert sm == "Thank you for your order!"
        print("Success Msg Verified")
        assert "checkout-complete.html" in t.driver.current_url
        time.sleep(1)

        t.back()
        time.sleep(1)

        t.logout()
    except Exception as e:
        print(e)
    finally:
        t.driver.quit()