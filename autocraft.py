import pyautogui
import time
import random

running = False

def scroll():
    pyautogui.scroll(-500)

def craft():
    time.sleep(5)
    w,h = pyautogui.size()
    while running:
        newTime = random.uniform(1,1.3)
        for _ in range(6):
            scroll()
        time.sleep(newTime)
        pyautogui.click(0.846*w,0.73*h)
        time.sleep(newTime)
        pyautogui.click(0.74*w,0.26*h)
        time.sleep(newTime)
        pyautogui.click(0.177*w,0.788*h)
        time.sleep(newTime)
        pyautogui.click(0.56*w,0.80*h)
        time.sleep(5.5)
        pyautogui.click(0.56*w,0.80*h)
        time.sleep(newTime)
