**[专栏导读](https://blog.csdn.net/weixin_51988935/article/details/173154391) · [CSDN 专栏](https://blog.csdn.net/weixin_51988935/category_13234160.html)**

**V3.1 更新**　修复第 02 期旧表迁移测试在 Windows 上有时未释放临时文件的问题。其余主包与 V3.0 一致，旧版读者只需重新下载 02 主包，口令不变。

按项目选一个 .7z 文件，用 7-Zip 和相应上下篇文末的口令解压。请先确认对应正文和资料领取说明已经上线。不要在公开评论、Issue 或截图中披露口令。GitHub 自动附加的 Source code 只包含仓库快照。

|期数|实训内容|加密包文件名|
|---|---|---|
|01|螺丝外观质检 · 双阈值和批次追溯|M2-Screw-Inspection-V3.7z|
|02|包装喷码核验 · OCR 与工单规则|02-InkCheck-V3.7z|
|03|视频安全帽检测 · 帧时效与丢帧|03-HelmetFrame-V3.7z|
|04|多工位质检 · 派工与交接核对|04-WeaveStation-V3.7z|
|05|AI 质检报告 · 统计、生成与审核|05-ShiftBrief-V3-Core.7z|
|06|设备维修知识库 · 版本检索和引用|06-ManualDesk-V3-Core.7z|
|07|生产异常分析智能体 · 工具调用与复核|07-TraceAgent-V3-Core.7z|
|08|多设备边缘巡检 · 断网补传与对账|08-DialEdge-V3.7z|

**第 05、06、07 期还需要同一份模型**。下载一次 `qwen2.5-0.5b-instruct-q4_k_m.gguf`，放在各工程的共同上级目录，保留原文件名。启动时程序会自动复制到各自的 model 目录并校验。也可以直接放入项目的 model 目录。三套工程均保留独立副本，请预留磁盘空间。

Windows 64 位，CPython 3.10 至 3.12，建议使用 3.10。首次安装依赖需要网络，使用可写目录，打开 `00-交付手册.html`，再双击 `启动系统.bat`。先查看本期说明中的样例和运行条件。PowerShell 下可运行 `Get-FileHash .\02-InkCheck-V3.7z` 与 `SHA256SUMS.txt` 中对应条目逐字核对。

模型来自 [Qwen 官方固定版本](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/tree/9217f5db79a29953eb74d5343926648285ec7e67)，Copyright 2024 Alibaba Cloud，原始权重未修改，Apache License 2.0 见 Qwen-LICENSE.txt。各项目依赖、教学样图的来源和处理方式详见各包内说明。项目仅供学习与复现实验，未提供工业现场验收或安全保证。

[下篇配套练习](https://github.com/jizhanghz/industrial-ai-projects/tree/main/labs) · [免费阈值实验](https://github.com/jizhanghz/industrial-ai-projects/blob/main/examples/screw_review.py)
