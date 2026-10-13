from selenium import webdriver
from selenium.webdriver.common.by import By # este módulo permite localizar elementos en la página web
import time 

def test_login_exitoso():

    driver = webdriver.Chrome() # esto inicia el navegador Chrome

    driver.get("https://saucedemo.com/")

    #time.sleep(2) # esto hace que el programa espere 2 segundos antes de continuar
    # LOCALIZAR ELEMENTOS DE LA PÁGINA WEB
    usuario = driver.find_element(By.ID, "user-name")
    password = driver.find_element(By.ID, "password")
    boton_login = driver.find_element(By.ID, "login-button")

    
    
    # INGRESAR DATOS PARA EL LOGIN
    usuario.send_keys("standard_user")
    password.send_keys("secret_sauce")

    time.sleep(2)
    
    #HACER LOGIN
    boton_login.click()

    titulo = driver.find_element(By.CLASS_NAME, "app_logo")

    # titulo = driver.find_element(By.CSS_SELECTOR, ".header_label > .app_logo") 
    # es otra forma de localizar el elemento 
    # titulo = driver.find_element(By.CSS_SELECTOR, ") 
    # VALIDAR LA URL DESPUÉS DEL LOGIN
    #assert driver.current_url == "https://www.saucedemo.com/inventory.html"
    assert titulo.text == "Swag Labs"
    
    #input("Presiona ENTER para cerrar")
    
    driver.quit() # esto cierra el navegador

#def test_login_usuario_invalido():

