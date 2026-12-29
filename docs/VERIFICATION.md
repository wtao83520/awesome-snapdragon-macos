# 核实记录 / Verification

本仓库的每个条目都不是从社媒帖子抄来的，而是通过 **GitHub REST API** 实测确认仓库存在，并记录 star 数、最近推送时间、最新 release 与许可证。

- **核实时间**：2026-12-29（UTC+8）
- **核实方式**：`GET /repos/{owner}/{repo}` 与 `GET /repos/{owner}/{repo}/releases/latest`，未认证请求
- **结果**：44 / 44 个仓库全部存在
- **复现**：`python3 scripts/check.py`（会重新拉取一遍并对比差异）

> ⚠️ **跑 `check.py` 前先看配额**：未认证请求限速 60 次/小时，而且是**按出口 IP** 计算的。在公司网络、校园网或云主机上这个 IP 常常是共享的，可能一开始就是 0 剩余。脚本遇到 HTTP 403/429 会停下来提示，而不会把限流误报成「仓库已删除」——这两个结论差别很大。想稳定复现请设置 `GITHUB_TOKEN` 环境变量（配额提升到 5000/小时）。

## 收录范围是怎么定的（以及漏过什么）

初版列表是**锚定在一篇社媒帖子的项目清单**上整理的，结果被验证出系统性缺口：

- 漏掉了 [GuangYiDing/OPPO-Pad-Mini-macOS-Release](https://github.com/GuangYiDing/OPPO-Pad-Mini-macOS-Release)（⭐4213）——它其实是**设备移植类里 star 最高的项目**，比初版当作头牌的 `yzddmr6/onepluspad-2pro-macos`（⭐3459）还高，而帖子根本没提它。
- UniXNU 官方组织共 **55 个仓库**，初版只收了 2 个。

后来改用 GitHub Search API 做**不依赖任何单一信源**的广域检索（`macos + snapdragon`、`macos + xnu + arm64`、`unixnu`、`"macOS 27"` 等组合，按 star 排序），才补上其余 12 个。

**教训**：这类合集不能只抄现成清单。`scripts/check.py` 只能验证「已收录的还活着吗」，验证不了「有没有漏」。要补漏得定期跑 Search API。

> star 数是快照，会变。表格里的「推送」日期比 star 更能说明项目是否还活着。

## 仓库快照

| 仓库 | ⭐ | 最近推送 | 最新 release | 许可证 |
| --- | ---: | --- | --- | --- |
| [tiann/iDroid](https://github.com/tiann/iDroid) | 22866 | 2026-12-29 | — | GPL-3.0 |
| [UniXNU/UniXNU](https://github.com/UniXNU/UniXNU) | 4463 | 2026-12-29 | — | NOASSERTION |
| [GuangYiDing/OPPO-Pad-Mini-macOS-Release](https://github.com/GuangYiDing/OPPO-Pad-Mini-macOS-Release) | 4213 | 2026-12-29 | — | NOASSERTION |
| [yzddmr6/onepluspad-2pro-macos](https://github.com/yzddmr6/onepluspad-2pro-macos) | 3459 | 2026-12-29 | v1.0.1 | NOASSERTION |
| [Snapintosh/Snapintosh](https://github.com/Snapintosh/Snapintosh) | 1409 | 2026-10-25 ⚠️ | — | NOASSERTION |
| [sqlsec/Snapdragon-Hackintosh](https://github.com/sqlsec/Snapdragon-Hackintosh) | 365 | 2026-12-29 | — | MIT |
| [UniXNU/UniXNU-sheng](https://github.com/UniXNU/UniXNU-sheng) | 338 | 2026-12-28 | v1.1.0 | NOASSERTION |
| [mccding/Snapdragon8Elite-Hackintosh](https://github.com/mccding/Snapdragon8Elite-Hackintosh) | 234 | 2026-12-28 | — | MIT |
| [lenzhang/UniXNU-xiaomipad8pro](https://github.com/lenzhang/UniXNU-xiaomipad8pro) | 200 | 2026-12-29 | — | NOASSERTION |
| [iOSNJBrepo/macOS-uke](https://github.com/iOSNJBrepo/macOS-uke) | 182 | 2026-11-08 ⚠️ | — | **无** |
| [yzddmr6/onepluspad-2pro-mainline](https://github.com/yzddmr6/onepluspad-2pro-mainline) | 159 | 2026-12-03 | v1.0.2 | NOASSERTION |
| [UniXNU/UniXNU-iceland](https://github.com/UniXNU/UniXNU-iceland) | 106 | 2026-12-28 | — | NOASSERTION |
| [yzddmr6/xiaomipad-8pro-mainline](https://github.com/yzddmr6/xiaomipad-8pro-mainline) | 94 | 2026-12-03 | — | NOASSERTION |
| [chenyuhao0628/legion-y700-gen4-macos](https://github.com/chenyuhao0628/legion-y700-gen4-macos) | 86 | 2026-12-29 | v1.0.2-elden | NOASSERTION |
| [Droid-VM-UniXNU/macOS-DroidVM](https://github.com/Droid-VM-UniXNU/macOS-DroidVM) | 76 | 2026-12-17 | — | MIT |
| [limingerf/UniXNU-tb710fu](https://github.com/limingerf/UniXNU-tb710fu) | 73 | 2026-12-28 | — | **无** |
| [breezeczz/UniXNU-caihong](https://github.com/breezeczz/UniXNU-caihong) | 70 | 2026-12-29 | — | NOASSERTION |
| [zus12873/unixnu-huanmeng](https://github.com/zus12873/unixnu-huanmeng) | 61 | 2026-12-27 | ota-v27.3.2 | NOASSERTION |
| [MiaM1ku/Y700-5th-Gen-macOS](https://github.com/MiaM1ku/Y700-5th-Gen-macOS) | 50 | 2026-12-28 | v0.2.19 | **无** |
| [fangjiejiee/xiaomi-pad-6pro-2-macos](https://github.com/fangjiejiee/xiaomi-pad-6pro-2-macos) | 48 | 2026-12-29 | 0.1.7 | NOASSERTION |
| [UniXNU/NativeMetal](https://github.com/UniXNU/NativeMetal) | 46 | 2026-12-29 | — | NOASSERTION |
| [xin1104/oneplus-pad-pro-macos](https://github.com/xin1104/oneplus-pad-pro-macos) | 43 | 2026-12-29 | v0.6.65 | NOASSERTION |
| [mccding/UniXNU-xiaomipad6spro](https://github.com/mccding/UniXNU-xiaomipad6spro) | 42 | 2026-12-04 | — | NOASSERTION |
| [Snapintosh/q1n1](https://github.com/Snapintosh/q1n1) | 41 | 2026-10-25 ⚠️ | — | MIT |
| [UniXNU/UniXNU-fuxi](https://github.com/UniXNU/UniXNU-fuxi) | 40 | 2026-12-29 | — | **无** |
| [Jakjjeong/UniXNU-gts8wifi](https://github.com/Jakjjeong/UniXNU-gts8wifi) | 36 | 2026-12-14 | — | NOASSERTION |
| [UniXNU/AdrenoMetal](https://github.com/UniXNU/AdrenoMetal) | 35 | 2026-12-17 | — | MIT |
| [a414339491-source/xiaomi-pad6max-macos](https://github.com/a414339491-source/xiaomi-pad6max-macos) | 31 | 2026-12-29 | v1.0.2 | MIT |
| [RanPray/Androi](https://github.com/RanPray/Androi) | 30 | 2026-12-29 | — | GPL-3.0 |
| [yzddmr6/TurnipMetal](https://github.com/yzddmr6/TurnipMetal) | 26 | 2026-12-29 | v1.0.0 | NOASSERTION |
| [Lux12138/unixnu-nabu](https://github.com/Lux12138/unixnu-nabu) | 24 | 2026-11-17 | — | NOASSERTION |
| [yzddmr6/ErhaiStatus](https://github.com/yzddmr6/ErhaiStatus) | 21 | 2026-12-27 | v1.2.1 | NOASSERTION |
| [UniXNU/UniXNU-marble](https://github.com/UniXNU/UniXNU-marble) | 18 | 2026-12-29 | — | NOASSERTION |
| [yzddmr6/GunyahVM](https://github.com/yzddmr6/GunyahVM) | 12 | 2026-11-30 | v1.8.0 | GPL-2.0 |
| [Snapintosh/SnapMetal](https://github.com/Snapintosh/SnapMetal) | 5 | 2026-10-25 ⚠️ | — | MIT |
| [AristraHane/AetherMetal](https://github.com/AristraHane/AetherMetal) | 2 | 2026-12-27 | — | NOASSERTION |
| [lenzhang/DirectMetal](https://github.com/lenzhang/DirectMetal) | 1 | 2026-12-28 | — | NOASSERTION |
| [Snapintosh/SnapAdreno](https://github.com/Snapintosh/SnapAdreno) | 1 | 2026-10-25 ⚠️ | — | MIT |
| [Snapintosh/SnapI2CHID](https://github.com/Snapintosh/SnapI2CHID) | 1 | 2026-10-24 ⚠️ | — | MIT |
| [Snapintosh/SnapQCC2072](https://github.com/Snapintosh/SnapQCC2072) | 1 | 2026-10-23 ⚠️ | — | MIT |
| [yzddmr6/DarwinBoot](https://github.com/yzddmr6/DarwinBoot) | 0 | 2026-11-29 | — | NOASSERTION |
| [zkrnb917813/onepluspad-2pro-macos-275g](https://github.com/zkrnb917813/onepluspad-2pro-macos-275g) | 0 | 2026-12-26 | — | NOASSERTION |
| [zus12873/NativeMetal](https://github.com/zus12873/NativeMetal) | 0 | 2026-12-27 | — | **无** |
| [yzddmr6/apfsprogs](https://github.com/yzddmr6/apfsprogs) | 0 | 2026-11-29 | — | **无** |

机器可读版本见 [`data/projects.json`](../data/projects.json)。

`NOASSERTION` 表示仓库有 LICENSE 文件但许可证不在 GitHub 的标准识别列表里（多为自定义或混合许可），不代表没有许可证；标 **无** 的是真的没有 LICENSE 文件——**这类项目复用和二次分发的法律状态不明确**，值得注意。

## 需要留意的信号

- **更新停滞（超过 45 天未推送）共 7 个**：`Snapintosh/SnapQCC2072`（67 天）、`Snapintosh/SnapI2CHID`（66 天）、`Snapintosh/Snapintosh`（65 天）、`Snapintosh/q1n1`（65 天）、`Snapintosh/SnapMetal`（65 天）、`Snapintosh/SnapAdreno`（65 天）等。收录不代表推荐，挑之前先看最近提交。
- **没有 LICENSE 文件共 6 个**：`iOSNJBrepo/macOS-uke`、`zus12873/NativeMetal`、`MiaM1ku/Y700-5th-Gen-macOS`、`yzddmr6/apfsprogs`、`limingerf/UniXNU-tb710fu`、`UniXNU/UniXNU-fuxi`。这类项目复用与二次分发的法律状态不明确。
- **star 低 ≠ 质量差**：GPU/驱动类仓库受众天然窄，`lenzhang/DirectMetal`（⭐1）、`Snapintosh/SnapAdreno`（⭐1）、`Snapintosh/SnapI2CHID`（⭐1）、`Snapintosh/SnapQCC2072`（⭐1） 都是关键组件，别只看 star 数判断价值。
- **仓库体积差异极大**：`UniXNU/UniXNU-marble` 约 253 MB、`GuangYiDing/OPPO-Pad-Mini-macOS-Release` 约 91 MB（含二进制资源），clone 前留意。
## 与社媒帖子说法的差异

帖子整体方向正确，但有几处需要修正或标注：

| 帖子说法 | 核实结果 |
| --- | --- |
| 「昨晚（12 月 27 日）发 v1.0.0 正式版」 | ✅ 属实，`v1.0.0` 发布于 2026-12-27。但**已经过时**：`v1.0.1` 发布于 2026-12-29 |
| 「经过 39 个预览版」 | ⚠️ 未逐一核对。可确认 `v0.15.0`(12-24)、`v0.16.0`(12-25)、`v0.17.0`(12-26) 均为 prerelease |
| 「不是虚拟机」 | ⚠️ **对平板路线成立，对笔记本路线不成立**。`Snapintosh` 是 EL2 hypervisor 方案 |
| 「不支持 iMessage、接力」 | ❓ 在上游 README 的支持状态表中**未找到对应条目**，本仓库不收录该说法 |
| 「Wi-Fi 仅支持 5 GHz」 | 🟡 上游写的是「5 GHz Wi-Fi（最宽 160 MHz）」，没有「仅」字 |
| 「16384 级压感笔」 | 🟡 上游标为**部分支持**：认不出的型号需在终端手动指定类型 |
| 「双向 AirDrop」 | 🟡 上游标为部分支持：**两边都要设为「所有人」** |
| 「8K 硬解」 | 🟡 H.264/HEVC 最高 8K，**VP9 为 4K** |
| 「CPU 介于 M2 与 M3 之间」 | ✅ 上游原文如此表述 |
| 「深度休眠一晚掉电约 2%」 | ✅ 上游原文一致 |
| 「不支持在线 OTA、FileVault」 | ✅ 上游支持状态表明确标 ❌ |
| （帖子未提） | ⚠️ 上游还标明**暂不支持依赖 Apple 安全芯片的高级数据保护** |
| （帖子未提） | ⚠️ **UniXNU 官方声明**：第三方仓库与预编译镜像均与官方无关，并劝退「专门为此买硬件」 |

## UniXNU 官方声明要点

来源：[UniXNU/UniXNU · docs/notice.md](https://github.com/UniXNU/UniXNU/blob/main/docs/notice.md)

1. 官方仓库**只**发布于 `github.com/UniXNU`，文档在 [unixnu.com](https://unixnu.com)，已记录移植见 Supported devices。
2. **UniXNU 不接受任何形式的赞助、捐赠或商业资金。**
3. 官方组织之外的第三方仓库、预编译安装包、社媒推广、个人收款渠道，**均不由 UniXNU 维护、与其无关**。
4. 许多单机移植直接复用或改编了 UniXNU 及上游项目（Droid-VM、Mesa 等）的核心组件；淡化上游基础、把移植包装成独立从零实现，不符合实际工作。
5. UniXNU 不认可把多个上游仓库合并成单机 monorepo 的做法。
6. 不认可技术仓库 README 里的消费向推广文案，以及在不对称环境下做出的性能对比。
7. **「不要专门为了跑这些实验性移植去购买硬件。」**

本仓库遵守第 3 条：只索引公开仓库，**不收录任何镜像站、网盘、安装包或收款链接**。