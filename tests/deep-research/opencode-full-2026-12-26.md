# deep-research-optimized × OpenCode 完整研究 A/B（2026-12-26）

問題（兩臂相同）：「Which token-saving tools actually save on the bill?」比較
headroomlabs-ai/headroom、rtk-ai/rtk、mksglu/context-mode、toon-format/toon，
每項：stars/license/機制/宣稱%（原文數字）/證據類型/最佳用途/主要 caveat，附來源 URL，最後 verdict。
模型相同：openrouter/deepseek/deepseek-v4.1-flash，OpenCode 1.18.34，`opencode run --auto --format json`。
環境：沙盒 sandbox 無 opencode（command not found），故用 test-machine-2 已登入環境暫存目錄
`/tmp/aiju-dr-ab-20261226/{a,b}`（同 Headroom 案），未改任何真設定。預算上限 US$0.10，實際總花費 US$0.0143。

- A baseline naive：自由研究，webfetch/bash 讀全文自選。
- B optimized：照技能五段——先寫 outline.yaml（項目/欄位/預算/停止條件）→ 腳本 GitHub API 瘦身欄位
  + README 只 grep 宣稱行（head -c 3000 截斷，不讀全文）→ 逐項 JSON（來源 URL+短引、缺欄 unknown）
  → claim-vs-source 落差表 → report.md+邊界。B 的 prompt 比 A 長 946 bytes（流程指令本身的成本）。

## 結果（provider 回報 token/cost，非估算；step_finish 事件加總）

| 指標 | A naive | B optimized | B vs A |
|---|---|---|---|
| cost USD | 0.00779 | 0.00650 | **-16.5%** |
| input tokens（非 cache） | 38,124 | 16,032 | **-57.9%** |
| cache_read tokens | 143,872 | 200,192 | +39.1% |
| output tokens | 2,029 | 4,889 | +141% |
| reasoning tokens | 2,282 | 1,921 | -15.8% |
| steps（step_finish） | 7 | 16 | +9 |
| tool calls | 13（bash 12, write 1） | 15（bash 7, write 6, edit 2） | +2 |
| 時間 | 34s | 43s | +9s |
| report.md | 4,816 bytes | 4,780 bytes | 相同量級 |

## 品質（對照真值：本地腳本 GitHub API + README grep，2026-12-26 查）

真值：headroom 82,603★ Apache-2.0、宣稱 21–57%（90%+ 僅重複 JSON/log）；
rtk 91,193★ Apache-2.0+BUSL-1.1、宣稱 up to 90% less command output、README 自承
「90% cut in command output is not a 90% cut in cost」、另引作者 benchmark 總成本 -20.2%；
context-mode 44,544★ ELv2（API=NOASSERTION）、宣稱 99.4% output **bytes** saved（self bench）；
toon 25,772★ MIT、宣稱 42.6% fewer tokens（benchmark）/範例 -43.6%。四者皆 self-reported。

- A：stars/license/宣稱/證據類型全對且最豐富（TOON 用 42.6% benchmark 數字、context-mode
  sandbox+FTS5 機制準確）；漏 rtk 的 20.2% 總成本數字；有一句假話「Only paywalled sources
  were available」。引用 7 個 URL 全有效（GitHub 頁面連結）。
- B：stars/license/宣稱全對，獨抓到 rtk 20.2% 總成本數字與 context-mode license 落差
  （NOASSERTION vs ELv2）並做成落差表；TOON 只用範例 -43.6%（未用 42.6% benchmark 標題數字），
  context-mode 機制較粗（漏 sandbox/索引）。引用 8 個 URL：6 個直接支撐、1 個是 23-byte
  指標檔（toon main README 只寫 packages/toon/README.md）、1 個 404
  （rtk 預設分支是 develop，B 引 main）——grep 路徑拿到了內容，但引的 URL 沒驗證。
- 兩臂 verdict 一致：無獨立帳單級證據；rtk（shell 重）/headroom（廣）最可能真省，
  context-mode 是 bytes 不是帳單，toon 只限 uniform JSON。

## 結論

- 優化流程把**新 input 砍 58%**，但帳單只省 **16.5%**：五段流程多了 9 步（每步重送
  cached system/context，cache_read +39%）與 2.4 倍 output（outline+4 份 JSON+落差表都要寫出來）。
  與 Headroom JSON 案同方向：省 payload ≠ 等比省帳單，步數與產出格式吃掉大半。
- 這個題目 naive 臂本身就不笨：agent 自選 bash+API、7 步完成，沒有讀爆全文；
  99.2% 是「結構化欄位段」的上限，不是完整研究的預期值。題目越大、來源全文越長，
  B 的 input 優勢越值錢；題目小而精時流程固定成本（步數/output）占比越高。
- B 的真價值在品質結構：落差表抓到 license 歧義與「宣稱 vs 原文」差距、逐項 JSON 可稽核；
  代價是引用 URL 需加一步驗證（B 有 1 個 404、1 個指標檔），技能應補「引用前 curl -I 驗證」。
- 邊界：單次跑、單一模型、單一題目（4 項、來源皆 GitHub）；agent 行為有隨機性，
  -16.5% 幅度需重跑確認；cache 計價依 provider 而異，換無 cache 折扣的模型 B 優勢會放大。
  未測：平行逐項 agent（B 是單 agent 依序）、非 GitHub 來源、更大題目（10+ 項）。

## 清理確認

test-machine-2 `/tmp/aiju-dr-ab-20261226` 已刪除並讀回確認不存在（ls: No such file or directory）。
未改 opencode 真設定、未發布/未貼文。總成本 US$0.0143 ≤ 上限 US$0.10。
