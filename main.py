from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.remote.remote_connection import LOGGER
import logging
logging.basicConfig(level=logging.INFO)
LOGGER.setLevel(logging.INFO)

AIRFOILS = [
    "2215",
    "2412",
    "2415",
    "2416",
    "4412",
    "4415",
    "4417",
    "4418"
]

def set_units(text: str):
    driver.find_element(value = "unitsButton").click()
    parent = driver.find_element(value = "unitsDropdown")
    for child in parent.find_elements(By.TAG_NAME, "a"):
        if child.get_attribute("textContent") == text:
            child.click()
            break

def set_thickness(percent: int):
    shapeButton.click()
    driver.execute_script(f"arguments[0].value = {percent}", driver.find_element(value = "slider3"))

def set_camber(percent: int):
    shapeButton.click()
    driver.execute_script(f"arguments[0].value = {percent}", driver.find_element(value = "slider2"))

def set_speed(speed: int):
    flightButton.click()
    driver.execute_script(f"arguments[0].value = {speed}", driver.find_element(value = "slider1"))

def set_altitude(alt):
    flightButton.click()
    driver.execute_script(f"""
arguments[0].step = 50;
arguments[0].value = {alt};
""", driver.find_element(value = "slider2"))

def set_angle(deg: int):
    shapeButton.click()
    driver.execute_script(f"arguments[0].value = {deg}", driver.find_element(value = "slider1"))

def set_chord_length(length: float):
    sizeButton.click()
    driver.execute_script(f"arguments[0].value = {length}", driver.find_element(value = "slider1"))

def set_wing_span(length: float):
    sizeButton.click()
    driver.execute_script(f"arguments[0].value = {length}", driver.find_element(value = "slider2"))

def get_lift():
    return driver.find_element(value = "liftBox").get_attribute("value")

def get_drag():
    return driver.find_element(value = "dragBox").get_attribute("value")

def get_clift():
    return driver.find_element(value = "cLiftBox").get_attribute("value")

def get_cdrag():
    return driver.find_element(value = "cDragBox").get_attribute("value")

def run_tests(file):
    for i in range(-20, 22, 2):
        logging.debug(f"Testing at angle {i}...")
        set_angle(i)
        time.sleep(0.1)
        file.write(f"{get_lift()}\t{get_drag()}\n")

options = Options()
options.add_argument("--headless=new")
options.add_argument("--window-size=1920,1080")
options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36")
driver = webdriver.Chrome(options=options)
driver.get("https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/foilsimstudent/")
driver.implicitly_wait(15)
time.sleep(1)
driver.switch_to.frame(driver.find_element(value = "bga-simulation-container"))
flightButton = driver.find_element(value = "flightButton")
shapeButton = driver.find_element(value = "shapeButton")
sizeButton = driver.find_element(value = "sizeButton")
set_units("metric")
set_chord_length(2)
set_wing_span(10)
for airfoil in AIRFOILS:
    logging.info(f"Testing NACA {airfoil}...")
    set_camber(int(airfoil[0]))
    set_thickness(int(airfoil[2:]))
    set_speed(65)
    set_altitude(1500)
    with open(f"NACA{airfoil} - 65.txt", "w") as file:
        logging.info(f"Testing at 65 kph, 1500 m...")
        run_tests(file)
    set_speed(130)
    set_altitude(2750)
    with open(f"NACA{airfoil} - 130.txt", "w") as file:
        logging.info(f"Testing at 130 kph, 2750 m...")
        run_tests(file)
driver.quit()
