# 跟我用 AI 做项目

[**前往 GitHub Releases 下载加密资料与模型**](https://github.com/jizhanghz/industrial-ai-projects/releases) ｜ [加密包与校验文件目录](downloads/)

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

## 用这些资料做什么

每个项目分上、下两篇。上篇从操作进入源码，沿着一条样例核对数据流。下篇用 AI 辅助编程实现一项可复验的改动，保留失败用例、调整依据和修复后的测试记录。源码、样例和本地手册在加密包内。订阅前请查看专栏已收录篇目。

八个项目的回归用例依次为 47、23、24、25、25、28、33、34 项。在 64 位 Windows 的 Python 3.10.10 与 3.12.7 两个版本上，逐套新建环境，各通过 239 项工程测试和 28 项练习测试。这些检查针对软件行为，模型效果另见各项目的测试数据与适用范围。

01 另提供[无需解压即可运行的小实验](examples/screw_review.py)。在该文件所在目录运行 `python screw_review.py`，对比复核预算变化前后的统计结果。

## 下篇配套练习

[进入 labs 下载练习](labs/)，按期号选择 01-lab.7z 至 08-lab.7z。每期的主包和练习包使用同一口令。上篇安装主工程，下篇再解压练习包，按照 study/说明.txt 操作。01 可单独运行，其余练习调用本期工程中的 inspection.py。28 项新增练习测试与主工程 239 项回归分开统计。
