# context-mode 實測

- 工具：mksglu/context-mode 2.2.22
- 日期：2026-12-20
- 環境：Mac (Apple Silicon)，Node v26.7.0，經 MCP ctx_index + ctx_search
- 宣稱：工具輸出少 99.4% bytes（中位數）

## 數據
| 工作 | 原始 | 回覆 | 減少 |
|---|---|---|---|
| GitHub Trending 週榜頁 | 613,064 B | 1,163 B | 99.81% |
| 雙北 AI 聚會雷達 | 58,023 B | 3,266 B | 94.37% |
| 總計 ctx_stats | 655.4 KB | 4.4 KB | 99.3%，約省 167K tokens |

正確性：查詢 orca 正確撈到本週 +19,157 星；查詢 FinTech 正確撈到時間地點。

## 踩坑
Node 18 直接掛：`SyntaxError: node:util does not provide styleText`，需要 Node 20+。在 test-machine（Node v18.19.1）實測重現。

## 結論
宣稱屬實。代價：search 回覆仍含雜訊連結；舊環境裝不起來。

## 補測 2026-12-20 傍晚：走通 + 真使用

機器盤點（10 台）：cloud-vm/Mac (Apple Silicon) Node 26、sandbox Node 22、test-machine/test-machine-2/test-machine-3 系統 Node 18、nas/cloud-vm-2 無 Node。
test-machine 其實有 nvm 裝好的 Node v26.14.0，只是 PATH 沒載入。載入後走通。
更正：engines 要求 Node >=24.15，不是 20+。sandbox 的 Node 22 也不夠。

test-machine 實測：Trending 613,070 B，ctx_stats 599.2 KB → 4.7 KB，99.2%，約省 152K tokens。
真使用：全域安裝後 setup 進 Codex（doctor PASS），Codex 真的用 ctx_index+ctx_search 回答 orca 本週 +19,157 星，總耗 20,085 tokens，多次 search 才找到。
安全發現：ctx_execute 不是隔離沙箱，能讀檔案系統、能 curl 外網。給 agent 用等於給 shell 權限，別當沙箱信任。
品質發現：raw HTML 搜尋回覆含大量 SVG 雜訊。

## 結案 2026-12-20
深入研究完成（授權 ELv2 非開源、單人維護、1.x CVE、宣稱出處）。記錄留存，資源釋放：Codex 設定還原、全域安裝卸除、~/.context-mode 明文紀錄刪除、測試目錄刪除。復刻方法見上。

## 科學 A/B 比對 2026-12-20（同任務、同機器 test-machine、同 Codex）
任務一：查 GitHub 本週熱門第一名。沒用：29,131 tokens。用了：23,111 tokens。省 6,020，約 21%。答案都對（Decepticon，本週 +9,188 星，榜單第一）。
任務二：在 3MB、6 萬行 log 裡找唯一錯誤碼。沒用：16,435 tokens。用了：16,375 tokens。只省 60，幾乎沒差。答案都對（NEEDLE-7749）。
白話結論：它擋掉的是「大頁面直接塞進 AI 腦袋」的部分，官方 99% 是那個部分；整趟任務還有很多固定成本，所以帳單實際省約 0–21%，看任務。原本就會用 grep 的任務，它幫不上忙。沒有抓到原本抓不到的東西。
