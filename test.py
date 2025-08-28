import time
import platform
from pynput.keyboard import Controller
import pyperclip

# 導入你主程式的函式
from inputfixer import get_keys_from_text, type_keys, get_selected_text, show_notification

# ------------------------------
# 模擬測試資料
# ------------------------------
test_sentences = [
    "8r5k",    # 注音鍵位亂碼示例
    "1qaz",    # 簡單聲母測試
    "3u9i0",   # 韻母+五音測試
]

# ------------------------------
# 測試流程
# ------------------------------
def integration_test():
    keyboard = Controller()

    for idx, sentence in enumerate(test_sentences):
        print(f"==== 測試句 {idx+1} ====")

        # 1. 模擬將文字放入剪貼簿
        pyperclip.copy(sentence)
        time.sleep(0.05)
        print(f"剪貼簿內容: {pyperclip.paste()}")

        # 2. 從剪貼簿抓取文字
        grabbed_text = get_selected_text()
        print(f"抓取文字: {grabbed_text}")

        # 3. 鍵位轉換
        keys_to_type = get_keys_from_text(grabbed_text)
        print(f"轉換鍵位: {keys_to_type}")

        # 4. 模擬鍵入
        print("模擬鍵入中...")
        type_keys(keys_to_type)
        print("鍵入完成")

        # 5. 測試通知（Windows/macOS）
        show_notification("輸入修正完成（測試）")
        time.sleep(0.5)  # 等待通知顯示

    print("==== 整合測試完成 ====")

# ------------------------------
# 執行整合測試
# ------------------------------
if __name__ == "__main__":
    integration_test()
