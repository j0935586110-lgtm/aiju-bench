# Headroom × OpenCode 真 agent A/B（2026-12-26 深度實測）

方法：同一模型 openrouter/deepseek/deepseek-v4.1-flash（OpenCode 1.18.34，test-machine-2 已登入環境，暫存目錄測後刪除）、同一任務、agent 用 bash cat 全檔進 context，原始 vs Headroom 預壓縮（library compress，HEADROOM_OFFLINE=1）。沙盒 sandbox 免費模型額度 429，故付費模型在 test-machine-2 跑；未用 wrap（會改寫 opencode.json 真設定）。

## 結果（provider 回報 token/cost，非估算）

| 任務 | 臂 | input | cache_read | output+reasoning | cost USD | 答案 |
|---|---|---|---|---|---|---|
| log 1,000 行（7 ERROR） | 原始 27,991 tok | 57,473 | 150,400 | 98+2,858 | 0.00952 | 全對（多步讀截斷輸出） |
| log 1,000 行 | 壓縮 1,320 tok（-95.3%） | 6,976 | 9,216 | 104+402 | 0.00122 | 全對，一步完成 |
| JSON 500 筆 | 原始 29,018 tok | 16,998 | 63,872 | 132+1,342 | 0.00321 | 全對（最後用 python 算） |
| JSON 500 筆 | 壓縮 13,527 tok（-53.4%） | 35,922 | 40,064 | 149+1,120 | 0.00550 | 全對，但多繞路 grep 表格格式 |

真值：log ERROR E42/E100/E250/E500/E750/E888/E999、共 1,000 行；JSON error 14、outlier id 377 latency 99999、次大 419。兩臂四題全對。

## 結論

- log：壓縮省到帳單，cost -87%（0.00952→0.00122），還少了多步讀取。
- JSON：payload 省 53%，帳單反而 +71%（0.00321→0.00550）。壓縮後的表格格式 agent 不熟，多花 tool call 摸索。壓 token ≠ 省帳單，格式可讀性與步數才是關鍵。
- 附件模式不可靠：OpenCode -f 附件會截斷（JSON 原始只進 8,105 input、答案全錯），測壓縮要用工具輸出或 proxy 路徑，別用附件。
- 邊界：單次跑、單一模型、合成資料；agent 行為有隨機性，JSON 倒賠需重跑多次確認幅度，方向（多步吃掉節省）與 context-mode/RTK 的分母問題一致。

深研要點：95% 來自字串/數字陣列與重複 log；README 已修訂 21–57%；CCR 原文預設只留 30 分鐘（proxy）且明文存本地 SQLite；官方準確率表 GSM8K/TruthfulQA 被獨立審計發現壓 0 token；telemetry beacon 預設開（HEADROOM_BEACON=off 關）；wrap opencode 是一級支援但會改設定檔需備份。
