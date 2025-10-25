from selenium import webdriver
import time
from selenium.webdriver.common.by import By

def test_login():
    driver = webdriver.Chrome()

    try:
        #Login
        driver.get("https://www.saucedemo.com/")
        driver.find_element(By.ID,"user-name").send_keys("standard_user")
        driver.find_element(By.ID,"password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()
        time.sleep(3)

        #Validación de la redireccion de la pagina
        assert '/inventory.html' in driver.current_url, "No se redirigio correctamente al inventario"

        print("Login exitoso y validado correctamente")

    except Exception as e:
        print(f"Error en test_login: {e}")
        raise 
          
    finally:
        driver.quit()