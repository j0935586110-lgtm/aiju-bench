# AI聚實測 aiju-bench

熱門 GitHub / agent 工具，別人搬星數，我們真跑。

每筆實測附：環境、版本、方法、原始數據、結論、踩過的坑、邊界。沒跑過的不寫；官方宣稱會標明未驗證。壓 token 不等於省帳單——我們量的是真帳單和任務完成率。

## 實測清單

| 工具 | 日期 | 白話結論 | 關鍵數據 |
|---|---|---|---|
| [context-mode](tests/context-mode/) | 2026-12-20 | 99% 只擋大頁面那一段，整趟帳單省 0–21% | 599.2 KB → 4.7 KB；科學 A/B 省 0–21%；ELv2 非開源 |
| [MoneyPrinterTurbo](tests/moneyprinterturbo/) | 2026-12-21 | 免費自動剪片走通，首輸出全黑要驗畫面 | build 163s、~40s/片、RAM ~932MiB、成本 0 |
| [Headroom](tests/headroom/) | 2026-12-26 | 95% 只在重複 log；JSON 壓一半帳單貴 71% | log 壓 98.5%、真帳單省 87%；JSON 壓 55.1%、帳單 +71% |
| [deep-research 優化版](tests/deep-research/) | 2026-12-26 | 贏在證據可稽核，不是保證省錢 | 欄位段省 99.2%；三題 A/B GitHub 型省 23–32%、文件型貴 53%、完成率 97.7% vs 100% |
| [low-cost-task-runner](https://github.com/j0935586110-lgtm/aiju-low-cost-task-runner) | 2026-12-24 | 腳本先算、模型只判斷，貼連結給 Muse 就能用 | A/B 省 98.0–99.8%；76 檔難任務省 96.6% |

## 實測標準

1. 真機真數據，沙盒先行，測完釋放資源
2. 科學 A/B：同任務、同機器、同模型，有用 vs 沒用
3. 量真帳單（provider 回報）與任務完成率，不只量壓縮率
4. 極白話，附來源與邊界；單次跑就明說單次
5. 可重跑：腳本與原始紀錄都在各測試目錄

## 投稿

歡迎放入你自己的實測和踩坑：附真實數據和環境，沒數據的 PR 會被自動檢查擋下。見 [CONTRIBUTING](CONTRIBUTING.md)。

Threads：[@aiju.tw](https://www.threads.com/@aiju.tw)

授權：MIT（見 [LICENSE](LICENSE)）。各被測專案授權以其官方 repo 為準。
