# AI聚實測 aiju-bench

熱門 GitHub / agent 工具，別人搬星數，我們真跑。

每筆實測附：環境（機器、版本）、方法、原始數據、結論、踩過的坑。沒跑過的不寫，官方宣稱會標明未驗證。

## 實測清單
| 工具 | 結論 | 數據 |
|---|---|---|
| [context-mode](tests/context-mode/) | 宣稱屬實，Node 要 20+ | 655.4 KB → 4.4 KB，99.3% 擋在 context 外 |

## 投稿
歡迎放入你自己的實測和踩坑。規則很簡單：附真實數據和環境，沒數據的 PR 會被自動檢查擋下。見 [CONTRIBUTING](CONTRIBUTING.md)。

Threads：[@aiju.tw](https://www.threads.com/@aiju.tw) 每日實用專案連載
