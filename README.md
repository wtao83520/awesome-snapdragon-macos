<div align="center">

# awesome-snapdragon-macos

**骁龙设备原生运行 macOS 的项目与教程合集（实验性、非官方）**
**Awesome list of native macOS-on-Snapdragon ports, drivers & guides (experimental, unofficial)**

[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![data refresh](https://img.shields.io/github/actions/workflow/status/wtao83520/awesome-snapdragon-macos/refresh-data.yml?label=data%20refresh)](https://github.com/wtao83520/awesome-snapdragon-macos/actions/workflows/refresh-data.yml)

不是虚拟机、不是远程串流、不是模拟器——Apple 的 XNU 内核直接跑在骁龙硬件上。

</div>

---

## ⚠️ 先读这一段

> **实验性项目，会清空设备全部数据。**
> 所有移植都需要解锁 Bootloader 并重新分区，**安装过程会清除 Android 及其他系统的全部数据**。原厂引导一般不被修改，多数项目支持刷回原厂，但失败仍可能让设备变砖。
>
> **UniXNU 官方声明**（[docs/notice.md](https://github.com/UniXNU/UniXNU/blob/main/docs/notice.md)）明确指出：官方仓库只发布于 `github.com/UniXNU`，**任何第三方仓库、预编译镜像、社媒推广与个人收款渠道均与 UniXNU 无关**；并特别警告 **「不要专门为了跑这些实验性移植去购买硬件」**。
>
> 本仓库只是索引，不背书任何单个项目，也不提供镜像或安装包。

## 这是什么

2026 年底，一批开发者把 macOS 的 XNU 内核原生移植到了高通骁龙平台上：平板（安卓机型）和笔记本（Windows on ARM 机型）都能开机直接进 macOS 桌面，能登录 Apple 账户、用 App Store 和 iCloud。

这个仓库收录**能找到的全部相关开源项目、驱动、工具与教程**，并按「框架 / 平板 / 笔记本 / 路线不同 / GPU 驱动 / 工具 / 教程」分类。每个条目都经过 [GitHub API 实测核实](docs/VERIFICATION.md)。

**本文不写 star 数、版本号、更新时间这类会过期的数字**——它们全部收敛在 [`data/projects.json`](data/projects.json) 里，由 [GitHub Actions](https://github.com/wtao83520/awesome-snapdragon-macos/actions/workflows/refresh-data.yml) 每天自动刷新并提交。想看实时数据请打开该文件，或本地跑 `python3 scripts/check.py`。

> **给 AI agent**：本仓库为「agent 阅读与使用」做了结构化设计。机器可读入口是 [`data/projects.json`](data/projects.json)；字段定义、查询流程（「我的设备能不能跑 macOS」怎么答）与硬性规则见 [`AGENTS.md`](AGENTS.md)。

**快速跳转**：[底层框架](#底层框架) · [平板](#平板) · [笔记本](#笔记本) · [路线不同](#路线不同虚拟机与-app-内运行) · [GPU 驱动](#gpu-驱动) · [工具与周边](#工具与周边) · [教程与资讯](#教程与资讯) · [能力边界](#能力边界) · [English](#english)

---

## 底层框架

| 项目 | 说明 |
| --- | --- |
| [UniXNU/UniXNU](https://github.com/UniXNU/UniXNU) | **这个领域的地基**。让 Darwin/XNU 跑在非苹果 ARM64 硬件上的跨设备框架：UEFI 引导、Apple 设备树生成、Kernel Collection 链接、XNU 补丁、共享图形与外设驱动。相当于 ARM 黑苹果界的 OpenCore。文档站 [unixnu.com](https://unixnu.com) |
| [UniXNU/UniXNU-sheng](https://github.com/UniXNU/UniXNU-sheng) | 小米平板 6S Pro（`sheng`）官方主线设备仓库，组织内维护 |
| [lenzhang/UniXNU-xiaomipad8pro](https://github.com/lenzhang/UniXNU-xiaomipad8pro) | 小米平板 8 Pro（`piano`）设备仓库 |

> **选型提示**：UniXNU 采用「共享上游核心 → SoC 通用层 → 单板仓库」分层模型。官方明确不认可把多个上游仓库拷贝、改名、合并成单机 monorepo 的做法，因为那样公共修复无法回流到其他设备。挑项目时，**是否保留 fork 关系、是否复用上游**是一个值得看的健康度指标。

> **相关技术路线（Apple 硬件，不计入条目）**：[nfzerox/macOSOniPad](https://github.com/nfzerox/macOSOniPad) 在 iPad Pro 11 英寸（A12Z）上裸金属运行 macOS，其 Credits 明确写明受 UniXNU 启发；同族还有 [CelestialSayuki/refract](https://github.com/CelestialSayuki/refract)（把新版 iOS / macOS 搬到老 Apple 硬件）与 [Pauli1Go/a12z-linux](https://github.com/Pauli1Go/a12z-linux)（同机型跑 Debian 13）。这些跑在 Apple 自研芯片上，与本仓库的骁龙定位不同，因此只作指路、不进表格与数据文件。

## 平板

### 一加 / OPPO 系

| 项目 | 设备 | 说明 |
| --- | --- | --- |
| [GuangYiDing/OPPO-Pad-Mini-macOS-Release](https://github.com/GuangYiDing/OPPO-Pad-Mini-macOS-Release) | OPPO Pad Mini（OPD2515，8.8 英寸 2.5K 144Hz OLED） | 原生 macOS 27.3，iPadOS 级触控体验，含启动镜像与双系统指南；release 附带 `manifest.json.sig` 签名与 `SHA256SUMS` 校验 |
| [yzddmr6/onepluspad-2pro-macos](https://github.com/yzddmr6/onepluspad-2pro-macos) | 一加平板 2 Pro（OPD2413）/ OPPO Pad 4 Pro（OPD2409）/ OnePlus Pad 3（OPD2415） | **完成度天花板**。三型号共用一个 `installer.img`，自动识别；8/12/16 GB + 256/512 GB 均可装。macOS 27.3.1 |
| [UniXNU/UniXNU-iceland](https://github.com/UniXNU/UniXNU-iceland) | OnePlus Pad 3 Pro（iceland / OPD2513，SM8850P） | **官方组织**维护的设备仓库，arm64e |
| [breezeczz/UniXNU-caihong](https://github.com/breezeczz/UniXNU-caihong) | 一加平板 Pro（OPD2404 / caihong，SM8650） | 原生 16 KiB 页，Adreno 750 走 NativeMetal；与下面 `xin1104` 是**同一台机器的两条路线** |
| [xin1104/oneplus-pad-pro-macos](https://github.com/xin1104/oneplus-pad-pro-macos) | 一加平板 Pro（OPD2404，骁龙 8 Gen 3） | 原生 16 KiB 内存页裸机运行，零 Vulkan 的 Adreno 750 Metal 3 硬件加速，144 Hz 内屏 + USB-C 外接双屏 |
| [zkrnb917813/onepluspad-2pro-macos-275g](https://github.com/zkrnb917813/onepluspad-2pro-macos-275g) | 同上（512 GB 机型） | 第三方：把默认「安卓 16 G + macOS 443 G」改成「安卓 275 G + macOS 184 G」的分区做法 |

### 小米系

| 项目 | 设备 | 说明 |
| --- | --- | --- |
| [mccding/Snapdragon8Elite-Hackintosh](https://github.com/mccding/Snapdragon8Elite-Hackintosh) | 小米平板 8 Pro（SM8750） | 零转译 Metal 管线：`Metal(AIR) → NIR → IR3 → PM4` 直编，脱离 Turnip/Vulkan；120 Hz、完整蓝牙、AirDrop |
| [lenzhang/UniXNU-xiaomipad8pro](https://github.com/lenzhang/UniXNU-xiaomipad8pro) | 小米平板 8 Pro | 见[底层框架](#底层框架) |
| [iOSNJBrepo/macOS-uke](https://github.com/iOSNJBrepo/macOS-uke) | 小米平板 7（`uke`，SM7675） | macOS-uke 路线 |
| [TongHuaQWQ/UniXNU-uke-macOS](https://github.com/TongHuaQWQ/UniXNU-uke-macOS) | 小米平板 7 / POCO Pad X1（`uke`，SM7675 / Adreno 732） | 原生 16 KiB 页 macOS 27.3，走 UniXNU；与上一行是**同一机器的两条路线** |
| [zus12873/unixnu-huanmeng](https://github.com/zus12873/unixnu-huanmeng) | 小米平板 6S Pro | macOS 27.3 bring-up 工作区、文档、脚本与多仓库工具 |
| [mccding/UniXNU-xiaomipad6spro](https://github.com/mccding/UniXNU-xiaomipad6spro) | 小米平板 6S Pro（sheng，SM8550） | 三系统持久冷启动：macOS / Debian / HyperOS |
| [a414339491-source/xiaomi-pad6max-macos](https://github.com/a414339491-source/xiaomi-pad6max-macos) | 小米平板 6 Max 14 | 裸金属 macOS 27.3（UniXNU / XNU 12377） |
| [fangjiejiee/xiaomi-pad-6pro-2-macos](https://github.com/fangjiejiee/xiaomi-pad-6pro-2-macos) | 小米平板 6 Pro（`liuqin`，骁龙 8+ Gen 1） | 触屏、弹出式屏幕键盘、键盘保护套；机内安装与更新 |
| [Lux12138/unixnu-nabu](https://github.com/Lux12138/unixnu-nabu) | 小米平板 5（nabu） | 设备仓库，经 GitHub Actions 构建 XNU 内核 |

### 小屏掌机（拯救者 Y700）

| 项目 | 设备 | 说明 |
| --- | --- | --- |
| [chenyuhao0628/legion-y700-gen4-macos](https://github.com/chenyuhao0628/legion-y700-gen4-macos) | 拯救者 Y700 四代（TB322FC） | **免解 Bootloader、保留原厂绿锁**，一键无损回安卓；Mac 或 Linux/WSL2 可直接用预编译套装组装，免 Docker/Xcode/KDK |
| [MiaM1ku/Y700-5th-Gen-macOS](https://github.com/MiaM1ku/Y700-5th-Gen-macOS) | 拯救者 Y700 五代 | 裸金属 macOS 27.3 |
| [Nothing1024/y700-gen3-macos](https://github.com/Nothing1024/y700-gen3-macos) | 拯救者 Y700 三代（TB321FU / SM8650P） | macOS 27.3（arm64e）板级移植，基于 UniXNU |

### 其他品牌

| 项目 | 设备 | 说明 |
| --- | --- | --- |
| [limingerf/UniXNU-tb710fu](https://github.com/limingerf/UniXNU-tb710fu) | 联想 TB710FU（SM8650Q-AB） | macOS 27 bring-up，锁定官方 UniXNU 版本 + GitHub Actions 构建。⚠️ **无 LICENSE 文件** |
| [Jakjjeong/UniXNU-gts8wifi](https://github.com/Jakjjeong/UniXNU-gts8wifi) | 三星 Galaxy Tab S8（SM-X700） | 实验性 UniXNU 移植，含驱动与构建脚本 |

## 笔记本

> ⚠️ **路线差异**：平板路线是 XNU 直接跑在 EL1（安卓本身的 Gunyah 虚拟化层不动）；而骁龙笔记本路线里，[Snapintosh](https://github.com/Snapintosh/Snapintosh) 是 **EL2 hypervisor** 方案（配套 [q1n1](https://github.com/Snapintosh/q1n1) 把 m1n1 重定向到骁龙笔记本）。所以「全都不是虚拟机」这句话对笔记本路线并不成立，看的时候注意区分。

| 项目 | 设备 | 说明 |
| --- | --- | --- |
| [Snapintosh/Snapintosh](https://github.com/Snapintosh/Snapintosh) | 华硕 A16（骁龙 X2 Elite） | EL2 hypervisor 与工具链；配套 [SnapMetal](https://github.com/Snapintosh/SnapMetal)、[SnapAdreno](https://github.com/Snapintosh/SnapAdreno)、[SnapI2CHID](https://github.com/Snapintosh/SnapI2CHID)、[SnapQCC2072](https://github.com/Snapintosh/SnapQCC2072)（Wi-Fi） |
| [sqlsec/Snapdragon-Hackintosh](https://github.com/sqlsec/Snapdragon-Hackintosh) | 联想 Yoga Slim 7x（骁龙 X Elite） | 原生启动 macOS 27，触控屏与四扬声器可用 |

## 路线不同：虚拟机与 App 内运行

> ⚠️ 下面这些**不是**「刷机的裸金属移植」，原理完全不同。放在这里是为了避免有人把它们当成同类方案，也方便对比。

| 项目 | 路线 | 说明 |
| --- | --- | --- |
| [tiann/iDroid](https://github.com/tiann/iDroid) | App 内运行 | 在普通 App 里原生运行**未修改**的 iOS / iPadOS / macOS / watchOS / tvOS，免 root、免模拟。GPL-3.0。本合集里 star 最高的相关项目，但形态与「刷机」无关 |
| [Droid-VM-UniXNU/macOS-DroidVM](https://github.com/Droid-VM-UniXNU/macOS-DroidVM) | Gunyah 客户机 | macOS 27 作为 DroidVM（Gunyah 上的 crosvm）客户机运行，含内核、原生 kext、Metal 插件与启动工具。MIT |
| [RanPray/Androi](https://github.com/RanPray/Androi) | App 内运行 | Rust 编写，在普通 App 内运行 iOS，免 root、免模拟器。GPL-3.0 |

### 延伸：手机线（iOS / iPadOS）

平板刷 macOS 之外，同一批人也在往手机上推 iOS / iPadOS。下表含 UniXNU 官方组织仓库与社区移植：

| 项目 | 设备 |
| --- | --- |
| [UniXNU/UniXNU-fuxi](https://github.com/UniXNU/UniXNU-fuxi) | 小米 13（fuxi，SM8550）iOS 27 |
| [UniXNU/UniXNU-marble](https://github.com/UniXNU/UniXNU-marble) | Redmi Note 12 Turbo（marble） |
| [melvincarroz/ios-hyper](https://github.com/melvincarroz/ios-hyper) | 小米 17 Pro Max，iOS 27 |
| [qiumochen/UniXNU-zizhan](https://github.com/qiumochen/UniXNU-zizhan) | 小米 MIX Fold 2（zizhan，SM8475），内屏 iPadOS 18.7.10 + Adreno 730，派生自 UniXNU-pong |

## GPU 驱动

金属（Metal）能不能跑，是这类移植成败的分水岭。目前有多条独立实现：

| 项目 | 说明 |
| --- | --- |
| [yzddmr6/TurnipMetal](https://github.com/yzddmr6/TurnipMetal) | 一加平板 2 Pro 项目自用驱动：Adreno 上原生 Metal 4、硬件光线追踪、网格着色器；OpenGL / OpenCL / WebGPU / PyTorch / MLX / llama.cpp 同样走 GPU |
| [AristraHane/AetherMetal](https://github.com/AristraHane/AetherMetal) | 基于 Mesa Turnip 的 Adreno 原生 Metal 驱动，支持 Metal 3/4、Apple7 之前 GPU family、光追、mesh shader；AIR 直编到 Adreno 机器码，不经 Metal→Vulkan 转译层 |
| [UniXNU/NativeMetal](https://github.com/UniXNU/NativeMetal) | **官方组织**维护：独立 Native Metal → Adreno 740 驱动，`AIR → NIR → IR3 → PM4`，输出 macOS Metal bundle |
| [UniXNU/AdrenoMetal](https://github.com/UniXNU/AdrenoMetal) | Metal API 前端与 metal2vulkan 转译（MIT） |
| [lenzhang/DirectMetal](https://github.com/lenzhang/DirectMetal) | 原生 Metal 3/4 驱动与 AIR-to-Adreno 编译器栈 |
| [zus12873/NativeMetal](https://github.com/zus12873/NativeMetal) | 上面官方 `UniXNU/NativeMetal` 的个人镜像/分支，建议直接用官方版 |

## 工具与周边

| 项目 | 说明 |
| --- | --- |
| [yzddmr6/ErhaiStatus](https://github.com/yzddmr6/ErhaiStatus) | macOS 状态栏面板：整机功耗、温度、内存、网络、充电、自动旋转、切系统 |
| [yzddmr6/GunyahVM](https://github.com/yzddmr6/GunyahVM) | 在高通 Gunyah 宿主上跑 Linux / Windows 虚拟机（GPL-2.0） |
| [yzddmr6/DarwinBoot](https://github.com/yzddmr6/DarwinBoot) | UniXNU 使用的 UEFI 引导器 |
| [yzddmr6/onepluspad-2pro-mainline](https://github.com/yzddmr6/onepluspad-2pro-mainline) | 一加平板 2 Pro 主线 Linux / Ubuntu 桌面（三系统共存里的 Ubuntu 用它装） |
| [yzddmr6/xiaomipad-8pro-mainline](https://github.com/yzddmr6/xiaomipad-8pro-mainline) | 小米平板 8 Pro 主线 Linux + Ubuntu |
| [yzddmr6/apfsprogs](https://github.com/yzddmr6/apfsprogs) | 实验性 APFS 工具（Linux 侧） |

## 教程与资讯

| 资源 | 说明 |
| --- | --- |
| [unixnu.com](https://unixnu.com) | UniXNU 官方文档站，含[支持设备列表](https://unixnu.com/devices/)与构建指南 |
| [安卓平板刷 macOS 完全教程](https://www.cnbugs.com/post-8722.html) | 7 款平板进度对照 + 一加平板 2 Pro 安装全流程 |
| [安卓平板运行 macOS：一个周末的工作量](https://cn-sec.com/archives/5696099.html) | 把「刷」这个字掰清楚：Gunyah、板级 UEFI、DarwinLoader、XNU 补丁四层拆解 |
| [快科技报道](http://news.pconline.com.cn/2187/21875751.html) | 项目开源初期的中文媒体报道 |

---

## 能力边界

以完成度最高的 [onepluspad-2pro-macos](https://github.com/yzddmr6/onepluspad-2pro-macos) 为例，以下**逐条来自其 README 的支持状态表**，不是转述社媒帖子。

> ⚠️ 这一节是**上游能力的快照**，上游迭代很快，具体数值与支持范围**一律以上游仓库为准**。本节的作用是帮你快速判断「值不值得点开看」，不是权威清单。核实记录见 [docs/VERIFICATION.md](docs/VERIFICATION.md)。

### ✅ 已经能用

| 能力 | 实测情况 |
| --- | --- |
| 原生运行 | XNU 直接驱动硬件，八核全开，最高 4.32 GHz，性能与同机 Linux 相当；16 GB 机型可用 15.26 GB |
| 图形 | Adreno 830 硬件加速，Metal 4、光追、网格着色器；PyTorch / MLX / llama.cpp 走 GPU |
| 外接显示器 | USB-C 直连或扩展坞，最高 5K 60 Hz、4K 120 Hz、1440p 144 Hz，支持 DSC；接电合盖当桌面主机 |
| 功耗 | 深度睡眠，**待机一晚约 2%**，亮屏空闲整机约 2 W；静止画面降 30 Hz |
| Apple 生态 | 可登录 Apple 账户、App Store、iCloud 云盘、日历、查找、推送 |
| 影音 | H.264 / HEVC / VP9 / AV1 硬解，最高 8K（VP9 为 4K）；H.264 / HEVC 硬编；六扬声器、双麦 |
| 输入 | 多点触控、16,384 级压感笔（含倾斜）、键盘盖、原生触控板三指/四指手势 |
| 充电 | SUPERVOOC 最高 80 W，支持 PPS 的 USB PD 直充 |
| 多系统 | Android / Ubuntu / macOS 共存，开机菜单或 `boot-switch` 切换 |

### 🟡 部分支持

- **AirDrop**：可与 Mac / iPhone 双向收发，但**两边都要设为「所有人」**
- **手写笔**：认不出的型号需要在终端里手动指定类型
- **相机**：前后摄都是系统摄像头，但**同一时间只能用一颗**
- **睡眠**：深度睡眠可被电源键、开盖、插电、预约时间唤醒，唤醒后 Wi-Fi 自动重连，但**睡眠期间不在后台同步数据**

### ❌ 暂不支持

- **x86 应用**：仅支持 arm64，没有转译层
- **系统在线更新（OTA）与 FileVault**
- **依赖 Apple 安全芯片的高级数据保护**

> 社媒帖子还提到「不支持 iMessage、接力」「Wi-Fi 仅 5 GHz」。前者我在上游 README 的支持状态表里**没找到对应条目**，未予采信；后者与上游「5 GHz Wi-Fi（最宽 160 MHz）」的表述一致，但上游没写「仅」字。细节见 [docs/VERIFICATION.md](docs/VERIFICATION.md)。

---

## English

**What this is.** In late 2026 a group of developers ported Apple's XNU kernel to run natively on Qualcomm Snapdragon hardware — both Android tablets and Windows-on-ARM laptops boot straight into a macOS desktop, with Apple ID, App Store and iCloud working. This repository indexes every port, Metal driver, tool and guide we could find, grouped by *framework / tablets / laptops / GPU drivers / tools / guides*.

**Every entry is verified** against the GitHub REST API; star counts and push dates are a snapshot ([docs/VERIFICATION.md](docs/VERIFICATION.md)).

**Two things worth knowing before you dive in:**

1. **These are experimental and destructive.** Installing wipes all data on the device and requires an unlocked bootloader. Failures can brick the tablet.
2. **The UniXNU project has published an official notice** stating that only repos under `github.com/UniXNU` are official, that third-party repos, prebuilt images and social-media promotion are unaffiliated, and explicitly advising **against buying hardware specifically for these ports**.

**Note on "not a VM".** The tablet route runs XNU at EL1 on bare metal. The Snapdragon *laptop* route is different: [Snapintosh](https://github.com/Snapintosh/Snapintosh) is an **EL2 hypervisor** approach. So "none of these are virtual machines" does not hold for the laptop side.

**Status is a moving target.** This repository deliberately contains no star counts, version numbers or push dates — those change daily and would go stale. All dynamic metadata lives in [`data/projects.json`](data/projects.json), refreshed automatically every day by GitHub Actions. Run `python3 scripts/check.py` locally to re-verify on demand.

## Contributing

PR 欢迎。请遵守 [CONTRIBUTING.md](CONTRIBUTING.md)：**只收录能公开验证的仓库**，附上设备型号与芯片，不要放镜像站或收款链接。

## License

[CC-BY-4.0](LICENSE) —— 内容可署名共享，代码与镜像请遵循各自上游项目的许可证。