# context-mode 實測

- 工具：mksglu/context-mode 2.2.22
- 日期：2026-12-20
- 環境：mac-m1，Node v26.7.0，經 MCP ctx_index + ctx_search
- 宣稱：工具輸出少 99.4% bytes（中位數）

## 數據
| 工作 | 原始 | 回覆 | 減少 |
|---|---|---|---|
| GitHub Trending 週榜頁 | 613,064 B | 1,163 B | 99.81% |
| 雙北 AI 聚會雷達 | 58,023 B | 3,266 B | 94.37% |
| 總計 ctx_stats | 655.4 KB | 4.4 KB | 99.3%，約省 167K tokens |

正確性：查詢 orca 正確撈到本週 +19,157 星；查詢 FinTech 正確撈到時間地點。

## 踩坑
Node 18 直接掛：`SyntaxError: node:util does not provide styleText`，需要 Node 20+。在 j-baa0（Node v18.19.1）實測重現。

## 結論
宣稱屬實。代價：search 回覆仍含雜訊連結；舊環境裝不起來。
