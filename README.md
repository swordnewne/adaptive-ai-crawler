# Adaptive AI Crawler

> 通用智能网页采集与结果核验框架（内部项目代号：S12）

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.12%2B-blue)
![Stage](https://img.shields.io/badge/Stage-Architecture%20%26%20P0%20Design-orange)

面向复杂网页与持续数据任务的通用智能数据采集平台。核心思路是**复用成熟采集引擎，自研任务规划、权限与访问策略、交互状态核验、业务结果一致性验证和数据质量治理**，避免重复造浏览器和解析器的轮子，也不把“HTTP 200”或“能解析出字段”误当成采集成功。

本仓库作为 S12 通用爬虫框架后续代码开发的正式落点，提前建立工程结构、设计文档与证据档案。

## 当前状态（如实说明）

项目目前处于 **总体架构定稿与 P0 核心模块设计/验证阶段**。2026-12-28 的架构研讨以“先出方案、不改业务代码”为前提，因此本仓库初始提交包含：

- 完整的《通用智能爬虫系统完整设计方案 V1.0》原稿
- 6 份 P0 专题设计与实测修订稿（Scrapling 源码审阅、公开诊断站对照、交互任务执行、真人选择模拟研究、底层键鼠事件核验）
- 6 份逐次实测证据 JSON 与 2 张统计图（原始相对链接完整保留）
- 可直接安装的标准 Python 工程骨架、CLI 入口占位与冒烟测试，后续框架代码统一进入 `src/adaptive_ai_crawler/`

**当前尚未提供生产采集引擎实现。** 仓库骨架安装与自检命令已经可用，核心采集模块按 [路线图](docs/ROADMAP.md) 陆续提交。

## 核心设计原则

1. **双引擎与多路径复用**：复用 Scrapling（HTTP / StealthySession / 自适应选择器 / Spider）与原生 Playwright，不把某一种客户端当作所有场景的最优解。
2. **访问许可与边界优先**：统一访问策略、robots 与域名白名单、频率预算、限流/验证页熔断；不绕过第三方登录、付费或访问控制。
3. **交互执行与证据核验分离**：点击/输入/滚动后必须检查控件值、焦点、DOM 状态、归属容器和业务回显，不能只凭“事件已派发”判定生效。
4. **业务结果一致性**：核对地点、时间、租期等查询条件与页面实际状态是否一致，核对声明商户数/分组覆盖与实收数量，隔离 `partial` 和 `failed` 批次。
5. **自适应定位加语义校验**：Scrapling 的相似元素重定位只用于提名候选，最终取值仍需通过字段类型、单位、范围和业务交叉验证。
6. **可回放证据链**：每次任务保留输入规格、规则版本、引擎版本、状态判定、证据索引、去重结果与 SQLite 事务记录，支持断点恢复和幂等重跑。

## 文档导航

### 总体架构

- [通用智能爬虫系统完整设计方案 V1.0（讨论稿原稿）](docs/design/general-intelligent-crawler-v1.md)：多引擎采集、网站自动分析、Agent 分层、自动修复、分布式调度、数据质量与实体识别、增量监控、权限治理及分阶段路线。

### P0 专题研究与实测证据

以下专题稿位于 [`docs/research/`](docs/research/)，稿内相对链接直接指向同目录 JSON/PNG 证据：

1. [Scrapling 专项研究与 P0 修订案](docs/research/S12_Scrapling_P0_20261228.md)
2. [Scrapling 与原生 Playwright 公开检测实测及 P0 修订](docs/research/S12_Scrapling_Public_Diagnostics_P0_20261228.md)
3. [静态与交互判定差异、五个开源项目实测及 P0 修订](docs/research/S12_Scrapling_Behavior_P0_20261228.md)
4. [通用采集系统 P0 补充设计：交互执行与结果核验](docs/research/S12_Scrapling_Task_Execution_P0_20261228.md)
5. [UXAgent、UXCascade 与真实购物选择对照](docs/research/S12_UXAgent_UXCascade_Human_Choice_P0_20261228.md)
6. [鼠标、滚动和键盘输入的本地对照](docs/research/S12_Input_Events_Scrapling_P0_20261228.md)

## 目标工程结构

```text
adaptive-ai-crawler/
├── src/adaptive_ai_crawler/
│   ├── planner/          # 自然语言/任务 YAML -> 可执行采集计划
│   ├── policy/           # 权限、域名/robots、频率预算、熔断与审计
│   ├── engines/          # HTTP / Scrapling / Playwright 多引擎适配与路由
│   ├── interaction/      # 页面交互步骤与执行器无关的动作协议
│   ├── verification/     # 交互状态核验、查询回显核验、业务一致性校验
│   ├── quality/          # 字段规范化、去重、覆盖率与数据质量分级
│   ├── storage/          # 原始层/清洗层/结果层存储、证据索引与断点恢复
│   ├── scheduler/        # 任务队列、重试、限速与后续分布式 worker 接口
│   └── cli.py            # 命令行入口
├── tests/                # 单元测试、本地合成站点回归与对账测试
├── examples/tasks/       # 声明式任务 YAML 示例
└── docs/                 # 总体设计、P0 专题稿与原始实测证据
```

## 当前仓库安装与自检

需要 Python 3.12+（仅安装骨架不强制拉取浏览器依赖）：

```bash
git clone https://github.com/swordnewne/adaptive-ai-crawler.git
cd adaptive-ai-crawler
python -m venv .venv
```

Windows PowerShell：

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -e ".[dev]"
adaptive-ai-crawler info
python -m unittest discover -s tests -v
```

后续安装采集引擎依赖（随着对应模块落地逐步启用）：

```bash
pip install -e ".[engines]"
playwright install chromium
```

## 开发约定

- 主分支：`main`
- 提交前运行 `python -m unittest discover -s tests -v` 和 `ruff check src tests`
- 任务产物、运行证据和本地数据库默认写入已被 `.gitignore` 忽略的 `runs/` 与 `*.sqlite3`，不将第三方受限数据直接提交进仓库
- 所有新引擎和修复规则必须附带离线/本地合成回归用例，不允许只凭单次成功页面验收

## License

[MIT License](LICENSE)。设计文档中引用的第三方开源项目、测试站点与公开数据集遵循各自原始许可证；代码仓库中的 MIT 许可不覆盖第三方商标、网站内容或外部数据。
