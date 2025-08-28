import time
import platform
from pynput.keyboard import Controller, Key
import pyperclip
import pystray
from pystray import MenuItem as item
from PIL import Image, ImageDraw
try:
    from plyer import notification
    plyer_available = True
except ImportError:
    plyer_available = False

# ------------------------------
# 注音鍵位對照表（聲母、韻母 + 五音）
# ------------------------------
key_map = {
    '1':'ㄅ', 'q':'ㄆ', 'a':'ㄇ', 'z':'ㄈ',
    '2':'ㄉ', 'w':'ㄊ', 's':'ㄋ', 'x':'ㄌ',
    'e':'ㄍ', 'd':'ㄎ', 'c':'ㄏ', 
    'r':'ㄐ', 'f':'ㄑ', 'v':'ㄒ', 
    '5':'ㄓ', 't':'ㄔ', 'g':'ㄕ', 'b':'ㄖ', 
    'y':'ㄗ', 'h':'ㄘ','n':'ㄙ',
    'u':'一', 'j':'ㄨ' ,'m':'ㄩ',
    '8':'ㄚ', 'i':'ㄛ', 'k':'ㄜ', ',':'ㄝ',
    '9':'ㄞ', 'o':'ㄟ', 'l':'ㄠ', '.':'ㄡ',
    '0':'ㄢ', 'p':'ㄣ', ';':'ㄤ', '/':'ㄥ',
    '0':'ㄦ', 
    '7':' ', '6':'ˊ', '3':'ˇ', '4':'ˋ','7':'˙',
}

# ------------------------------
# 文字轉鍵位
# ------------------------------
def get_keys_from_text(text):
    return [char if char in key_map else char for char in text]

# ------------------------------
# 模擬逐字鍵入
# ------------------------------
def type_keys(keys):
    keyboard = Controller()
    for key in keys:
        keyboard.press(key)
        keyboard.release(key)

# ------------------------------
# 取得反白文字（剪貼簿方式）
# ------------------------------
def get_selected_text():
    keyboard = Controller()
    if platform.system() == 'Darwin':  # macOS
        with keyboard.pressed(Key.cmd):
            keyboard.press('c')
            keyboard.release('c')
    else:  # Windows / Linux
        with keyboard.pressed(Key.ctrl):
            keyboard.press('c')
            keyboard.release('c')
    time.sleep(0.05)
    return pyperclip.paste()

# ------------------------------
# 顯示通知（僅 Windows/macOS）
# ------------------------------
def show_notification(message):
    if platform.system() in ['Windows', 'Darwin'] and plyer_available:
        notification.notify(title="輸入修正", message=message)

# ------------------------------
# 執行輸入修正流程
# ------------------------------
def correct_input(icon, item):
    text = get_selected_text()
    if not text:
        show_notification("無法取得反白文字")
    else:
        keys_to_type = get_keys_from_text(text)
        type_keys(keys_to_type)
        show_notification("輸入修正完成")

# ------------------------------
# 建立系統工作列圖標
# ------------------------------
def create_image():
    image = Image.new('RGB', (64, 64), "black")
    draw = ImageDraw.Draw(image)
    draw.rectangle([0, 0, 64, 64], fill="blue")
    return image

icon = pystray.Icon("InputFixer", create_image(), "輸入修正程式", menu=pystray.Menu(
    item("修正輸入", correct_input),
    item("離開", lambda icon, item: icon.stop())
))

# ------------------------------
# 啟動常駐圖標
# ------------------------------
icon.run()
