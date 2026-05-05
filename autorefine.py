import pyautogui
import time
import random

running = False

def refines():
    time.sleep(5)
    w,h = pyautogui.size()
    while running:
        newTime = random.uniform(1,1.3)
        pyautogui.click(0.945*w,0.287*h)
        time.sleep(newTime)
        pyautogui.click(0.945*w,0.287*h)
        time.sleep(newTime)
        pyautogui.click(0.945*w,0.287*h)
        time.sleep(newTime)
        pyautogui.click(0.253*w,0.932*h)
        time.sleep(4.5)
        pyautogui.click(0.486*w,0.804*h)
        time.sleep(newTime)