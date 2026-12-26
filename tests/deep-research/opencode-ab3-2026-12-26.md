# deep-research-optimized 三題 A/B：用量 + 完成率（2026-12-26）

方法：3 題 × 2 臂，同模型 openrouter/deepseek/deepseek-v4.1-flash，OpenCode 1.18.34，
test-machine-2 隔離目錄（--dir，snapshot 關），預算上限 US$0.30。A=沒用技能自由研究；B=技能五段
（outline→腳本抓欄位→逐項 JSON→URL 驗證→落差表→report）。兩臂要求欄位相同。
真值事前抓：GitHub API（stars/license/language/year/branch）、README grep 宣稱、
官方文件（Cloudflare/GitHub/Vercel limits）。完成率=欄位正確/總欄位（每臂 44 欄）。

題目：T1 GitHub 結構比較 4 repo×5 欄=20；T2 宣稱查證 3 repo×4 欄=12
（LLMLingua/LiteLLM/claude-code-router）；T3 非 GitHub 官方文件 3 家×4 欄=12
（Cloudflare Pages/GitHub Pages/Vercel Hobby 免費限制）。

## 用量（provider 回報）

| 題 | 臂 | cost USD | input | cache_read | output | steps | 時間 |
|---|---|---|---|---|---|---|---|
| T1 | A 沒技能 | 0.00472 | 30,755 | 12,928 | 177 | 4 | 21s |
| T1 | B 技能 | 0.00364 | 15,579 | 48,128 | 2,014 | 7 | 15s |
| T2 | A 沒技能 | 0.00676 | 41,174 | 64,512 | 1,438 | 4 | 16s |
| T2 | B 技能 | 0.00459 | 16,870 | 67,968 | 1,557 | 7 | 18s |
| T3 | A 沒技能 | 0.01275 | 69,136 | 434,048 | 2,584 | 14 | 56s |
| T3 | B 技能 | 0.01946 | 57,310 | 840,320 | 9,171 | 39 | 122s |
| **合計** | **A** | **0.02423** | **141,065** | 511,488 | 4,199 | 22 | 93s |
| **合計** | **B** | **0.02769** | **89,759** | 956,416 | 12,742 | 53 | 156s |

B vs A：帳單 **+14.3%（更貴）**、新 input **-36.4%**、步數 +141%、時間 +68%。
分題：T1 B 省 22.9%、T2 B 省 32.1%、T3 B 貴 52.6%（39 步，官方文件頁面難 grep，
流程反覆抓頁面，cache 重送 840k 吃光節省）。

## 完成率

| 指標 | A 沒技能 | B 技能 |
|---|---|---|
| 欄位正確 | **44/44 = 100%** | 43/44 = 97.7% |
| 結論正確 | 3/3 題全對 | 3/3 題全對 |
| 引用 URL 有效 | 15/15 | 13/13（另 1 個 API 模板字串非引用） |
| unknown 處理 | 無 unknown、無編造 | 1 個誠實 unknown（Cloudflare 商用：無官方明文，不猜） |
| 產物 | 只有 report.md | outline+逐項 JSON+落差表+report，可稽核 |

B 唯一失分欄是 Cloudflare 商用標 unknown（A 推論 Yes 且正確）；B 沒猜錯，是保守。
兩臂都沒編造數字。T2 兩臂都正確抓到 LiteLLM/CCR「no fixed % claim」與
LLMLingua「up to 20x」；B 另有落差表指出 20x 是壓縮比不是帳單 %。

## 結論（誠實）

- GitHub 型研究（API 欄位+README grep）：技能省 23–32% 帳單、input 砍半，完成率同級。
- 非 GitHub 官方文件研究：技能這次更貴更慢（+53%），流程固定成本+頁面難抓；
  完成率還少 1 欄（保守 unknown）。
- 合計技能不省錢（+14%），省的是新 input（-36%）；步數/output/cache 重送是帳單主因，
  與前一題（-16.5%）合看：省不省看題型，GitHub 結構題省、文件題賠。
- 技能真價值仍是可稽核產物（JSON/落差表/unknown 不編造），不是保證省錢。
- 邊界：每題每臂單次跑、單模型；agent 隨機性大（T3 B 39 步可能是尾部事件）；
  完成率天花板效應（題目對 naive 不難，A 本來就 100%）。

## 成本與清理

有效跑總花費 US$0.0519 ≤ 上限 0.30。另有作廢首跑（未加 --dir，檔案寫入家目錄
互相污染，5 跑 US$0.0331 + 1 跑中途中止）已刪除產物並重跑，數字不計入上表。
test-machine-2 暫存目錄測後刪除確認；未改 opencode 真設定、未發布。
