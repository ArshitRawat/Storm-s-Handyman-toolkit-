import pyautogui
import time
import random
running = False
def clicker():
    time.sleep(5)

    while running:
        newTime = random.uniform(1.5,1.9)
        pyautogui.click()
        time.sleep(newTime) 
