# MiroFish Skill - 群体智能预测引擎

> **版本**: 1.1.0
> **灵感来源**: cclank/news-aggregator-skill + wshobson/agents
> **升级日期**: 2026-03-09

---

## 🎯 核心功能

MiroFish 是一个基于多智能体仿真的预测引擎技能，通过构建高保真数字世界，让成千上万个智能体进行交互演化，预测未来走向。

**适用场景**:
- 🔥 舆情推演 - 舆论事件发展预测
- 📈 金融预测 - 市场趋势分析
- 📚 小说推演 - 故事情节预测
- 🎬 影视分析 - 剧集发展预测
- 🏢 企业决策 - 战略效果模拟
- 💡 创意探索 - 灵感碰撞推演

---

## 📁 文件结构

```
mirofish/
├── SKILL.md                          # 主技能定义文件
├── MISTAKES.md                       # 错误日志与学习
├── templates.md                      # 交互式菜单模板
├── implementation_plan.md            # 自动化实现计划
├── README.md                         # 本文件
│
├── .agent/workflows/                 # 工作流定义
│   ├── daily_prediction_briefing.md  # 每日预测简报
│   └── scenario_prediction.md        # 场景化预测
│
└── instructions/                     # 场景指令模板
    ├── briefing_public_opinion.md    # 舆情推演
    ├── briefing_finance.md           # 金融预测
    ├── briefing_novel.md             # 小说推演
    └── briefing_entertainment.md     # 创意娱乐
```

---

## 🚀 快速开始

### 唤醒技能

说出以下任一关键词激活：
- `如意如意`
- `MiroFish菜单`
- `预测菜单`
- `显示选项`

### 主菜单

```
🎯 MiroFish 群体智能预测引擎

### 核心预测功能
| # | 名称 | 描述 |
|---|------|------|
| 1 | 🔮 舆情事件推演 | 预测舆情走向、热度变化 |
| 2 | 📈 金融趋势预测 | 股市、加密货币分析 |
| 3 | 📚 小说结局推演 | 基于已有内容预测故事走向 |
| 4 | 🎬 影视剧情推演 | 预测剧集发展、角色命运 |
| 5 | 🏢 企业决策预演 | 战略决策效果模拟 |
| 6 | 📊 产品发布模拟 | 预测市场反应、用户反馈 |

请输入序号 (1-6):
```

---

## 📋 使用示例

### 示例1: 舆情推演

```
用户: 用MiroFish预测一下XX公司危机事件的走向

系统:
🔥 舆情推演模式

请提供事件描述（新闻链接或文字描述）...
[用户输入材料]

请选择推演维度：
1. 传播路径
2. 情感演变
3. 关键节点
4. 应对效果

确认参数后开始推演...
[执行预测]

📄 报告已生成，关键发现：
- 热度将在24小时内达到峰值
- 建议在第6小时发布官方声明
- 预计3天后热度自然消退
```

### 示例2: 金融预测

```
用户: 分析一下特斯拉股票未来一周走势

系统:
📈 金融预测模式

正在获取TSLA市场数据...
技术信号：MACD金叉，RSI 65
市场情绪：贪婪指数 72

预测结果：
- 短期（1周）：震荡上行，目标价$185-195
- 关键支撑位：$175
- 风险提示：美联储议息会议影响
```

### 示例3: 小说推演

```
用户: 预测一下我写的玄幻小说后续发展

系统:
📚 小说推演模式

请上传最近3章内容...
[用户上传]

已识别主要角色：
- 主角：性格谨慎，目标突破元婴期
- 反派：隐藏化神期修为

推演结果：
- 第51章：主角发现秘境线索
- 第55章：与反派首次正面交锋
- 最终结局预测：主角突破，反派被击败
```

---

## 🔧 配置文件

### 预测档案配置

创建 `~/.mirofish/profiles/custom.yaml`:

```yaml
name: "自定义档案"
description: "针对特定领域的深度预测"

sources:
  - "https://rsshub.app/weibo/search/关键词"
  - "https://rsshub.app/zhihu/hotlist"

prediction:
  goal: "预测该领域未来7天的发展趋势"
  rounds: 40
  num_agents: auto
  output_format: "report"

filters:
  min_heat: 1000
  max_events: 8
```

---

## 🎓 从 news-aggregator-skill 学到的模式

### 1. 渐进式披露 (Progressive Disclosure)
- 通过菜单引导用户逐步输入
- 避免一次性要求过多信息
- 智能体根据上下文自动识别场景

### 2. MISTAKES.md 模式
- 记录所有错误及其根因
- 提供 Prevention Strategies
- 持续改进技能可靠性

### 3. 交互式菜单系统
- 序号快速选择 (1-35)
- 触发词唤醒 (`如意如意`)
- 子菜单分类导航

### 4. 预配置档案 (Profiles)
- 5种预置档案（综合、财经、科技、社会、创意）
- 一键切换不同预测场景
- 支持自定义档案

### 5. 统一报告模板
- 标准化的预测报告格式
- 包含置信度、风险提示、行动建议
- 支持多种输出格式

### 6. 工作流系统
- `.agent/workflows/` 目录
- 可复用的预测流程定义
- 自动化任务编排

---

## 🔄 与 wshobson/agents 集成

### 使用 Agent Teams 进行并行预测

```bash
# 并行多场景预测
/team-predict "XX事件" --scenarios opinion,finance,social

# 多维度验证
/team-review ~/prediction_report.md --reviewers logic,consistency,feasibility
```

### 使用 Conductor 管理预测项目

```bash
# 初始化预测项目
/conductor:setup

# 创建预测轨道
/conductor:new-track "Q2市场趋势预测"

# 执行并验证
/conductor:implement --verify
```

---

## 📊 成本估算

| 轮次 | 预计积分 | 预计时间 | 适用场景 |
|------|----------|----------|----------|
| 10轮 | ~50积分 | 2-3分钟 | 概念验证 |
| 20轮 | ~100积分 | 4-6分钟 | 快速分析 |
| 30轮 | ~150积分 | 6-9分钟 | 标准预测 |
| 50轮 | ~250积分 | 10-15分钟 | 深度分析 |
| 100轮| ~500积分 | 20-30分钟 | 学术研究 |

---

## 🛠️ 故障排除

| 问题 | 解决方案 | 参考 |
|------|----------|------|
| 服务无法启动 | 检查Node.js (18+)和Python (3.11-3.12) | MISTAKES.md |
| API调用失败 | 确认.env中API密钥配置正确 | MISTAKES.md |
| 模拟卡顿 | 减少轮次或智能体数量 | SKILL.md |
| 积分耗尽 | 等待下月重置或购买额外积分 | MISTAKES.md |

---

## 📝 更新日志

### v1.1.0 (2026-03-09)
- ✅ 添加完整 frontmatter (version, trigger, inputs/outputs)
- ✅ 添加 When to Use This Skill 章节
- ✅ 添加 Pre-flight Checks 章节
- ✅ 添加 Best Practices 和 Common Pitfalls
- ✅ 添加 Integration Patterns
- ✅ 创建 MISTAKES.md 错误日志
- ✅ 创建 templates.md 菜单模板
- ✅ 创建工作流文件 (.agent/workflows/)
- ✅ 创建场景指令模板 (instructions/)
- ✅ 添加自动化实现计划

### v1.0.0 (2026-03-09)
- 初始版本
- 基础预测功能实现

---

## 📚 参考文档

- [MiroFish GitHub](https://github.com/666ghj/MiroFish)
- [news-aggregator-skill](https://github.com/cclank/news-aggregator-skill)
- [wshobson/agents](https://github.com/wshobson/agents)
- [OASIS Simulation Engine](https://github.com/camel-ai/oasis)

---

## 🤝 贡献

欢迎提交 Issue 和 PR 来改进这个技能。

---

**让未来在数字沙盘中预演，助决策在百战模拟后胜出** 🔮

*MiroFish Skill v1.1.0 | Powered by Multi-Agent Simulation*
