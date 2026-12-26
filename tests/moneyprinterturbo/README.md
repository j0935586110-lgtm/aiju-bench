# MoneyPrinterTurbo 實測紀錄（結案）

- 環境：sandbox（3.7Gi RAM、Docker 29.5.3），容器上限 3g/2cpu/pids256，用完銷毀；2026-12-21，使用者同意沙盒執行
- Repo：harry0703/MoneyPrinterTurbo，150,010 星、MIT、2026-12-20 push；shallow clone 346MB
- 建置：official 鏡像 163 秒，image 776MB（磁碟 2.93GB）；預設中國鏡像在台灣要改 build-arg
- 產片：自備腳本 + 本地素材 + Edge TTS + 字幕，42 秒（重跑 40 秒），峰值 RAM 約 932MiB，無 OOM
- 產出：1080x1920、7.7 秒、241KB；字幕走 edge provider，不需 faster-whisper
- 成本：0，沒用 API key。線上素材/LLM 腳本需 key，免費路線要自備腳本與素材
- 踩坑：--subtitle-enabled 是開關不能加 true；root 產出檔案需容器清理；長建置會被執行 timeout 取消，要背景跑
- 清理：容器/image//tmp 全刪並驗證；未發布
