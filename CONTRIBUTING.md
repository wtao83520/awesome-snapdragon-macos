# 贡献指南 / Contributing

感谢你想补充这个合集。为了让它能长期保持可信，请遵守以下几条。

## 收录标准

**可以收录：**

- GitHub 上**公开**的、与「在非苹果 ARM64 硬件（骁龙为主）上原生运行 macOS / Darwin / XNU」相关的仓库
- 底层框架、Metal / GPU 驱动、UEFI 引导、设备树、内核补丁、刷机工具、状态栏应用等周边
- 有实质内容的教程站点与技术分析文章

**不收录：**

- ❌ 网盘、镜像站、预编译安装包的分发链接
- ❌ 任何收款、捐赠、付费群、带货链接
- ❌ 纯转发社媒内容的账号或仓库（没有代码、没有文档）
- ❌ 已经删除、归档或无法访问的仓库
- ❌ 纯营销号整理的「合集的合集」
- ❌ 跑在 **Apple 自研芯片**（A 系列 / M 系列）上的项目 —— 本仓库只收骁龙 / 高通硬件。这类项目会在 README 里以「相关技术路线」的形式指路，但**不计入条目，也不写进 `data/projects.json`**。所以 README 里出现的仓库数可能多于数据文件的条目数，这是故意的，不是漏收。

> 这三条不是洁癖：UniXNU 官方已声明第三方预编译镜像与收款渠道与其无关，且此类渠道是纠纷与安全风险的主要来源。详见 [docs/VERIFICATION.md](docs/VERIFICATION.md)。

## 提交 PR 时请提供

1. **仓库链接**（`owner/repo` 形式）
2. **设备型号与芯片**，例如「小米平板 8 Pro / SM8750」
3. **一句话说明它解决什么问题**，不要复制 README 原文
4. 如果是教程/文章，请给出**标题与发布日期**

## 格式

新增条目请按类别插入表格，保持列对齐：

```markdown
| [owner/repo](https://github.com/owner/repo) | 设备名（芯片） | 一句话说明 |
```

同时把仓库加进 `data/projects.json`，字段参照已有条目。

## 改完之后

```sh
python3 scripts/check.py
```

脚本会重新核实 `data/projects.json` 里的全部仓库，报告已失效、已归档、以及长期未更新的条目。**如果它报红，请先修再提 PR。**

## 关于动态数据（重要）

**README 里不要写 star 数、版本号、更新时间、仓库体积。** 这些数字每天都在变，写进正文就等于写下一个会过期的错误信息。

动态元数据只放在 `data/projects.json`，由 [GitHub Actions 每天自动刷新](.github/workflows/refresh-data.yml)。所以：

- 新增条目时，`stars` / `pushed` / `latest_release` / `license` 这几个字段**填 `null` 或 `0` 就行**，CI 下一次运行会用 API 的真实值覆盖。
- 你真正需要写好的是 `repo`、`url`、`category`、`note` 这几个**稳定字段**。
- 想立刻拿到真实数据，本地跑 `python3 scripts/check.py --update`（需要 `GITHUB_TOKEN`，否则可能撞上限流）。

判断项目是否还活跃，看 `data/projects.json` 的 `archived`、`pushed`、`license`、`verified` 四个字段，含义见 [docs/VERIFICATION.md](docs/VERIFICATION.md)。

## 行为准则

保持就事论事。这是一个技术索引，不是阵营讨论区；对上游项目的架构分歧（例如是否采用 monorepo）请引用原始声明，不要替任何一方下结论。