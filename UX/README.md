# UX & Frontend Design Skills (v2.0.0)

本目录存放升级后的三套模块化设计技能，基于 `PRODUCT.md`（产品真相）与 `DESIGN.md`（视觉系统）双上下文契约协同流转。

## 技能组成

| 技能 | 版本 | 职责定位 | 核心能力 |
| :--- | :--- | :--- | :--- |
| [`ux-designer/`](./ux-designer/) | `2.0.0` | 上游产品与 UX 策略 | 4 种界面模式（`Persuade`/`Operate`/`Read`/`Experience`）、编码前 Shape 访谈协议、量化 UX 评审 Rubric（认知负荷 8 项 + ≤4 法则 + Nielsen 0–4 分 + P0–P3 分级 + 双盲评审）、反 AI 腔微文案规范 |
| [`frontend-design/`](./frontend-design/) | `2.0.0` | 下游 UI 工艺与工程落地 | 工艺底线（9 项机械校验 + 反 AI 视觉套路红线 + 行业约束矩阵）、Refinement vs Redesign 契约、6 个按需加载原子指令（`bolder-quieter`/`distill`/`harden`/`clarify`/`polish`/`onboard`）、可配置中英文文案静态检查脚本 `copy_lint.py` |
| [`luxury-brand-design/`](./luxury-brand-design/) | `2.0.0` | 标准可插拔 `DESIGN.md` 风格包 | 卡地亚风奢华极简视觉系统、WCAG AA 校验通过的暖灰象牙/卡地亚红/香槟金 Token、零阴影锐角组件规范与升级版 `cartier-base.css` |

## 交付格式

- **源码目录**：`UX/ux-designer/`、`UX/frontend-design/`、`UX/luxury-brand-design/`（可直接用于开发维护与版本迭代）
- **模型直接加载包**：`UX/packages/*.skill`（可直接导入 Manus 等支持 `.skill` 格式的 Agent 平台）
- **开发者阅读版汇总**：`UX/docs/*-readable.md`（单文件完整源码汇总，便于快速评审与团队分享）
