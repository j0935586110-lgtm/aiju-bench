# 沙盒實測流程（可復刻）

實驗機：sandbox（4GB RAM / 4 核 / Docker）。真使用驗證機：test-machine。危險專案永不進 test-machine。

1. 先查來源：作者、授權、install script、依賴、CVE
2. 進沙盒：`./run.sh <name> <image> <cmd>`，預設無網路、1GB、唯讀、cap 全丟
3. 需要下載：先驗證來源，再 `NET=1`，跑完關
4. 記錄：環境/方法/原始數據/結論/踩坑，進 tests/<name>/
5. 結案釋放：刪容器、刪測試目錄、解除 agent 設定、卸全域安裝，只留記錄
