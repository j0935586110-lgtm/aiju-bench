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

## 真 agent 帳單 A/B（OpenCode，2026-12-26）

壓縮率不等於帳單。這段量的是 provider 回報的真 token 與真成本，不是 tiktoken 估算。完整原始紀錄見 [opencode-ab-2026-12-26.md](opencode-ab-2026-12-26.md)。

### 方法

- 同一模型：`openrouter/deepseek/deepseek-v4.1-flash`，經 OpenCode 1.18.34 已登入環境執行；同一任務、同一份合成資料，只差「原始檔」vs「Headroom library `compress()` 預壓縮檔」（`HEADROOM_OFFLINE=1`）。
- agent 用 bash `cat` 把全檔讀進 context 後回答問題；不用 OpenCode `-f` 附件（實測附件會截斷：JSON 原始只進 8,105 input、答案全錯）。
- 沙盒免費模型額度回 429，付費模型改在 test-machine-2 暫存目錄跑，測後刪除；未用 wrap（會改寫 `opencode.json` 真設定，見風險段）。
- 真值（事前埋好）：log 共 1,000 行、ERROR 為 E42/E100/E250/E500/E750/E888/E999；JSON error 14 筆、異常值 id 377 latency 99999、次大 419。四題答案全對。

### 原始數據（provider 回報）

| 任務 | 臂 | 檔案 token | input | cache_read | output+reasoning | cost USD | 答案 |
|---|---|---:|---:|---:|---:|---:|---|
| log 1,000 行（7 ERROR） | 原始 | 27,991 | 57,473 | 150,400 | 98+2,858 | 0.00952 | 全對（多步讀截斷輸出） |
| log 1,000 行 | 壓縮（-95.3%） | 1,320 | 6,976 | 9,216 | 104+402 | 0.00122 | 全對，一步完成 |
| JSON 500 筆 | 原始 | 29,018 | 16,998 | 63,872 | 132+1,342 | 0.00321 | 全對（最後用 python 算） |
| JSON 500 筆 | 壓縮（-53.4%） | 13,527 | 35,922 | 40,064 | 149+1,120 | 0.00550 | 全對，但多繞路 grep 表格格式 |

### 帳單結論

- **log：省 87%**（US$0.00952 → US$0.00122），壓縮還讓 agent 從多步讀取變一步完成。
- **JSON：貴 71%**（US$0.00321 → US$0.00550）。payload 省 53%，但壓縮後的表格格式 agent 不熟，多花 tool call 摸索，把節省吃光還倒賠。
- 一句話：**壓 token ≠ 省帳單，格式可讀性和 agent 步數才是關鍵。**

## 風險（附來源）

1. **Telemetry 預設開**：匿名 beacon 預設開啟，回報壓縮比例、計數、provider/model ID、OS/架構；官方說不送 prompt、completion、程式碼、檔案路徑。關閉方式：`HEADROOM_BEACON=off`、`HEADROOM_TELEMETRY=off`、`DO_NOT_TRACK=1` 或 `HEADROOM_OFFLINE=1`。我們實測全程 `HEADROOM_OFFLINE=1`。來源：官方 README Telemetry 段（https://github.com/headroomlabs-ai/headroom ）。
2. **CCR 原文明文存本地、預設 30 分鐘**：proxy 模式下，壓縮前原文存本地 SQLite（`ccr_store.db`），未加密，預設保留 30 分鐘（`HEADROOM_CCR_TTL_SECONDS` 可調），過期後模型只剩壓縮版。敏感 log 開之前先想清楚；不想落盤可用 `HEADROOM_CCR_BACKEND=memory`。來源：官方 Security Model 文件（https://docs.headroomlabs.ai/docs/security-model ）。
3. **wrap 會改設定檔，裝前先備份**：`headroom wrap <tool>`（含 opencode）會把 agent 設定改成經本地 proxy，並可能安裝額外 MCP 元件；`headroom unwrap <tool>` 可還原。我們實測刻意不用 wrap，就是不想動真設定檔；要用的人先備份設定再 wrap。來源：官方 README Agent wrap 段（https://github.com/headroomlabs-ai/headroom ）。
4. **官方準確率表要打折看**：獨立審計發現官方表 GSM8K/TruthfulQA 那幾列其實壓了 0 token——沒壓當然答案不變。引用官方數字前先看它到底壓了多少。

## 結論（白話）

- 95% 是真的，但只在「重複 log」這種資料；JSON 省一半左右；程式碼和文章幾乎省不到。
- 答案品質：錯誤、異常值全保留，log 省略有明說還能回收原文，不是偷刪。
- 適合：agent 工具輸出、log、JSON 陣列多的場景。不適合：主要讀文章/程式碼的人。JSON 重度使用者先小規模試真帳單，別只看壓縮率。

## 邊界（誠實講）

- **單次跑、單一模型、合成資料**：真帳單 A/B 每臂只跑一次、只用 DeepSeek V4.1 Flash 一個模型、資料是合成的 log/JSON，不是真實生產流量。
- **JSON 貴 71% 的幅度待重跑確認**：agent 行為有隨機性，+71% 這個數字需重跑多次才能定幅度；方向（多步摸索吃掉節省）與 context-mode/RTK 的分母問題一致，但單次結果不當定論。
- 沙盒壓縮率是 tiktoken 估算；只有 OpenCode A/B 段是 provider 回報的真帳單。
- 未測：proxy/wrap 模式、[ml] 散文壓縮、跨 agent 記憶、output 壓縮。不能拿本頁宣稱這些。
- 版本與星數是 2026-12-26 快照（headroom-ai 0.46.0）。

來源：https://github.com/headroomlabs-ai/headroom ；https://docs.headroomlabs.ai/docs/security-model
重跑：bench.py / bench2.py（本目錄）；真帳單原始紀錄：[opencode-ab-2026-12-26.md](opencode-ab-2026-12-26.md)
