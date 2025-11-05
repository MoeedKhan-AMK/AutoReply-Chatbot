import pyautogui
import pyperclip
import time

# Step 1: Click on the browserchat icon
pyautogui.click(960, 1055)
time.sleep(1)  # short delay to let chat window open

# Step 2: Drag to select text
pyautogui.moveTo(699, 198)
pyautogui.dragTo(635, 994, duration=2, button='left')
# time.sleep(0.5)

# Step 3: Copy the selected text
pyautogui.hotkey('ctrl', 'c')
pyautogui.click(635, 994)  # to deselect text
# time.sleep(0.5)               

# Step 4: Read text from clipboard
copied_text = pyperclip.paste()
 
# Step 5: Print to verify
print("Copied Text:\n", copied_text)
