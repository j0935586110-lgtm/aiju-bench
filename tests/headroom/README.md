# Headroom 硬核實測（2026-12-26）

- 專案：headroomlabs-ai/headroom，headroom-ai 0.46.0，Apache-2.0
- 宣稱：脆上最高省 95%；README 21–57% input、JSON/log 90%+、散文很少
- 環境：沙盒 sandbox（Ubuntu, Python 3.13 venv），HEADROOM_OFFLINE=1，compress() library 模式，model=gpt-4o 計數，tiktoken cl100k 獨立複算，每案跑 3 次取中位時間
- 測後已刪除 ~/aiju-headroom-test（420MB venv），資源釋放

## 結果（同機同資料，壓縮前→後）

| 資料型態 | token 前 | token 後 | 省 | 關鍵事實保留 |
|---|---|---|---|---|
| JSON 500 筆工具輸出 | 29,005 | 13,014 | **55.1%** | 異常值 99999 ✓、錯誤列 14/14 ✓、首尾列 ✓（轉表格格式） |
| log 3,000 行 | 85,975 | 1,332 | **98.5%** | ERROR 7/7 ✓、省略 2,954 行 INFO 有標示、附回收 hash |
| JSON 20 筆（小） | 1,162 | 543 | 53.3% | 表格格式 |
| 真實 Python 程式碼 120KB | 27,281 | 27,254 | 0.1% | 幾乎不壓 |
| 散文/RAG 300 段 | 11,700 | 11,700 | 0.0% | 完全不壓（無 [ml] 模型） |

壓縮耗時 0.001–0.026 秒，可忽略。

## 結論（白話）

- 95% 是真的，但只在「重複 log」這種資料；JSON 省一半左右；程式碼和文章幾乎省不到。
- 答案品質：錯誤、異常值全保留，log 省略有明說還能回收原文，不是偷刪。
- 適合：agent 工具輸出、log、JSON 陣列多的場景。不適合：主要讀文章/程式碼的人。
- 邊界：本次測 library compress()，未測 proxy/wrap 模式與 [ml] 散文壓縮；token 為 tiktoken 估算，非實際帳單。

來源：https://github.com/headroomlabs-ai/headroom
重跑：bench.py / bench2.py（本目錄）
