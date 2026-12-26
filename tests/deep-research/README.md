# deep-research-optimized A/B（2026-12-26）
任務：比較 8 個研究 repo 的 stars/license/pushed/archived/language。
Baseline（模型讀 8 份 README 全文）：166,456 bytes。
Optimized（腳本 GitHub API 只取欄位瘦身 JSON，模型只判斷）：1,343 bytes。
省 99.2% context；欄位答案相同（API 為權威源，README 反而可能過期）。
邊界：只測結構化欄位段；語意比較（架構/品質）仍需讀選定來源，不能全省。單次、未用 OpenCode 付費重跑（避免無謂成本，方法同 Headroom 案）。
