"""
TODO:

"""
# from dotenv import load_dotenv
import os

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time


print("*** BETA V0.01 ***")
# GLOBAL VARIABLES
TIMEOUT = 2  # seconds
HEADLESS = False
PROJECT_ID = 6537 #flavortown projectID
message = "Testing devlog input"
attachment = ""
# Define the login URL and credentials



# Configure Chrome options
chrome_options = Options()
if HEADLESS == True:
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--disable-gpu") # For Windows systems
    chrome_options.add_argument("--no-sandbox") # For Linux systems

chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--disable-extensions")
chrome_options.add_argument("--disable-background-networking")
chrome_options.add_argument("--disable-sync")
chrome_options.add_argument("--disable-default-apps")
chrome_options.add_argument("--disable-renderer-backgrounding")
chrome_options.add_argument("--mute-audio")
chrome_options.add_argument("--blink-settings=imagesEnabled=false")  # Disable images
chrome_options.set_capability("pageLoadStrategy", "eager")
chrome_options.add_argument("--user-data-dir=/Users/nathanyin/Library/Application Support/Microsoft Edge")
chrome_options.add_argument("--profile-directory=Default")
# Initialize WebDriverxw
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
driver.get(f"https://flavortown.hackclub.com/projects/{PROJECT_ID}/devlogs/new")

# Insert Devlog Text
devlog_body_textarea = WebDriverWait(driver, TIMEOUT).until(
    EC.presence_of_element_located((By.ID, "post_devlog_body"))
)
devlog_body_textarea.send_keys(message)
time.sleep(200)
driver.quit()
