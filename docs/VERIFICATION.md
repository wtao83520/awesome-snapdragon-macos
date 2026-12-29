# 核实记录 / Verification

本仓库的每个条目都不是从社媒帖子抄来的，而是通过 **GitHub REST API** 实测确认仓库真实存在。

## 动态数据放在哪里

**本文和 README 都不写 star 数、版本号、更新时间、仓库体积这类会过期的数字。**

它们全部收敛在一个地方：[`data/projects.json`](../data/projects.json)。该文件由 [GitHub Actions 工作流 `refresh-data`](https://github.com/wtao83520/awesome-snapdragon-macos/actions/workflows/refresh-data.yml) **每天自动刷新并提交**，字段包括：

| 字段 | 含义 |
| --- | --- |
| `stars` | star 数 |
| `pushed` | 最近推送日期 |
| `latest_release` | 最新 release 标签（无则为 `null`） |
| `license` | 许可证 SPDX 标识；`null` 表示**仓库没有 LICENSE 文件** |
| `archived` | 是否已归档 |
| `verified` | 最近一次核实是否成功 |

想看实时数据：打开 [`data/projects.json`](../data/projects.json)，或本地跑 `python3 scripts/check.py`。

> **为什么不在 README 里放数字**：GitHub README 是纯静态 Markdown，不能执行 JavaScript，所以表格里不可能有真正实时的数值。放在正文里就一定会过期，放进来就是误导。因此选择「正文只留稳定信息（项目名、设备、芯片、用途、路线），动态元数据交给 CI 维护的数据文件」。

## 核实方式与复现

- **方式**：`GET /repos/{owner}/{repo}` 与 `GET /repos/{owner}/{repo}/releases/latest`
- **复现**：`python3 scripts/check.py`（重新拉取全部仓库并打印差异报告）
- **自动刷新**：`python3 scripts/check.py --update`（把结果写回 `data/projects.json`，CI 用的就是这条）

> ⚠️ **跑 `check.py` 前先看配额**：未认证请求限速 60 次/小时，而且是**按出口 IP** 计算的。在公司网络、校园网或云主机上这个 IP 常常是共享的，可能一开始就是 0 剩余。脚本遇到 HTTP 403/429 会停下来提示，而不会把限流误报成「仓库已删除」——这两个结论差别很大，我们真的踩过。想稳定复现请设置 `GITHUB_TOKEN` 环境变量（配额提升到 5000/小时，CI 里自动注入）。

## 怎么判断一个项目还活着

别凭印象，按下面顺序看 `data/projects.json`：

1. **`archived: true`** → 作者已归档，别再指望更新
2. **`pushed` 距今很久** → 可能停滞。`check.py` 会把超过 45 天未推送的条目单独列出来
3. **`license: null`** → 没有 LICENSE 文件，复用与二次分发的法律状态不明确
4. **`verified: false`** → 最近一次核实没成功（可能是删除、改名或限流），需要人工确认

`license` 字段里的 `NOASSERTION` **不代表没有许可证**：它表示仓库有 LICENSE 文件，但许可证不在 GitHub 的标准识别列表里（多为自定义或混合许可）。真正的「没有」是 `null`。

**star 低 ≠ 质量差。** GPU 与驱动类仓库受众天然很窄，很多是某个设备移植的关键组件，star 个位数但不可替代。别只看 star 判断价值。

## 收录范围是怎么定的（以及漏过什么）

初版列表是**锚定在一篇社媒帖子的项目清单**上整理的，结果被验证出系统性缺口：

- 漏掉了 [GuangYiDing/OPPO-Pad-Mini-macOS-Release](https://github.com/GuangYiDing/OPPO-Pad-Mini-macOS-Release)——它其实是**设备移植类里 star 最高的项目**，比初版当作头牌的 [yzddmr6/onepluspad-2pro-macos](https://github.com/yzddmr6/onepluspad-2pro-macos) 还高，而帖子根本没提它。
- UniXNU 官方组织共 **55 个仓库**，初版只收了 2 个。

后来改用 GitHub Search API 做**不依赖任何单一信源**的广域检索（`macos + snapdragon`、`macos + xnu + arm64`、`unixnu`、`"macOS 27"` 等组合，按 star 排序），才补上其余 12 个。

**教训**：这类合集不能只抄现成清单。`scripts/check.py` 只能验证「已收录的还活着吗」，验证不了「有没有漏」。**补漏得定期跑 Search API**，这一步目前仍是手工的。

## 与社媒帖子说法的差异

> 下表记录的是**核实当时**的对照结果，属于历史核查记录；上游项目迭代很快，现状请以其仓库为准。

帖子整体方向正确，但有几处需要修正或标注：

| 帖子说法 | 核实结果 |
| --- | --- |
| 「昨晚（12 月 27 日）发 v1.0.0 正式版」 | ✅ 属实。但核实当天上游已发布更高的 patch 版本，帖子发布时即已落后 |
| 「经过 39 个预览版」 | ⚠️ 未逐一核对。可确认 `v0.15.0`、`v0.16.0`、`v0.17.0` 均标记为 prerelease |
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