import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

# Importamos la lista de resultados desde conftest
from conftest import resultados

BASE_URL = "http://localhost:5173"


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


def test_login_exitoso(driver):
    """Prueba positiva: login con credenciales correctas"""
    inicio = time.time()
    estado = "FALLIDO"
    mensaje = ""

    try:
        driver.get(BASE_URL)

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "username"))
        )

        driver.find_element(By.ID, "username").send_keys("admin")
        driver.find_element(By.ID, "password").send_keys("123456")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        message = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.ID, "message"))
        )

        assert "Login exitoso" in message.text
        assert "success" in message.get_attribute("class")

        estado = "EXITOSO"
        mensaje = "Login realizado correctamente con credenciales válidas."

    except Exception as e:
        mensaje = str(e)

    duracion = round(time.time() - inicio, 2)

    resultados.append({
        "nombre": "Login Exitoso (Positivo)",
        "descripcion": "Verifica que el login funciona con usuario y contraseña correctos",
        "estado": estado,
        "mensaje": mensaje,
        "duracion": duracion
    })

    assert estado == "EXITOSO", mensaje


def test_login_fallido(driver):
    """Prueba negativa: login con credenciales incorrectas"""
    inicio = time.time()
    estado = "FALLIDO"
    mensaje = ""

    try:
        driver.get(BASE_URL)

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "username"))
        )

        driver.find_element(By.ID, "username").send_keys("usuario_malo")
        driver.find_element(By.ID, "password").send_keys("clave_incorrecta")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        message = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.ID, "message"))
        )

        assert "incorrectos" in message.text
        assert "error" in message.get_attribute("class")

        estado = "EXITOSO"
        mensaje = "El sistema rechazó correctamente las credenciales inválidas."

    except Exception as e:
        mensaje = str(e)

    duracion = round(time.time() - inicio, 2)

    resultados.append({
        "nombre": "Login Fallido (Negativo)",
        "descripcion": "Verifica que el sistema muestra error con credenciales incorrectas",
        "estado": estado,
        "mensaje": mensaje,
        "duracion": duracion
    })

    assert estado == "EXITOSO", mensaje