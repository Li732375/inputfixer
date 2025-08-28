# InputFixer 專案 README

## 專案簡介

**InputFixer** 是一個桌面常駐工具，主要解決「輸入法未切換」造成的亂碼問題。
當使用者在文字欄位中輸入中文卻忘記切換輸入法（例如：注音、倉頡、五音），結果顯示為英數與符號的混合亂碼時，本工具可透過右鍵選單修正為原本應有的繁體中文輸入狀態。

修正方式不是直接替換文字，而是模擬「使用者重新逐字輸入」的過程，讓候選字保持在輸入法的未確定狀態，使用者仍可逐字修改或選字。

---

## 功能特色

* 支援 **注音鍵盤** 與 **五音輸入法** 的鍵位對照修正。
* 使用者只需 **反白文字 → 右鍵選單 → 修正**，即可直接替代原內容。
* 模擬實際鍵盤輸入，輸入法會產生候選字，保留使用者選字彈性。
* 常駐系統工作列，隨時可呼叫。
* Windows/macOS 會彈出簡短通知提示「輸入修正完成」，Linux 版本則靜默處理。

---

## 系統需求

* Python 3.8+
* 支援平台：Windows / macOS / Linux (X11, Wayland 支援可能受限)

---

## 安裝步驟

1. 下載專案

   ```bash
   git clone https://github.com/yourname/InputFixer.git
   cd InputFixer
   ```

2. 安裝必要套件

   ```bash
   pip install -r requirements.txt
   ```

3. 確認系統已安裝中文輸入法（注音或五音）。

---

## 使用方法

1. 執行程式

   ```bash
   python main_inputfixer.py
   ```

   執行後程式會常駐於系統工作列。

2. 修正流程

   * 在任何應用程式中 **反白亂碼文字**
   * 點擊右鍵選單中的 **修正輸入**
   * 工具會自動替換為模擬輸入狀態
   * Windows/macOS 會顯示「輸入修正完成」通知

---

## 測試方式

專案內提供 **整合測試程式**：

```bash
python integration_test.py
```

測試流程會：

1. 模擬剪貼簿抓取文字
2. 測試鍵位轉換
3. 模擬逐字輸入
4. 顯示通知（非 Linux）

---

## 套件依賴

* `pynput` → 模擬鍵盤輸入
* `pyperclip` → 讀取剪貼簿
* `pystray` → 系統工作列圖示
* `Pillow` → 建立 tray icon
* `plyer` → 顯示通知（僅 Windows/macOS）

安裝方式：

```bash
pip install pynput pyperclip pystray Pillow plyer
```

---

## 限制與注意事項

* 僅支援繁體中文環境。
* 目前支援鍵位對照：**注音鍵盤**、**五音輸入法**。
* Linux 平台未顯示氣泡通知（可考慮改用 `notify-send`）。
* 需確保焦點停留於文字輸入欄位，否則模擬輸入無效。

---

## 授權

MIT License

---
