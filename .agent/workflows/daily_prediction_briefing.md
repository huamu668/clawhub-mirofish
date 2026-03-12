# Daily Prediction Briefing Workflow

> 每日预测简报工作流 - 自动扫描热点并进行多维度预测推演
> 灵感来自 cclank/news-aggregator-skill

---

## 触发条件

用户输入以下任一命令时激活：
- `如意如意`
- `预测日报`
- `每日简报`
- `/daily-briefing`

---

## 预配置档案 (Profiles)

### 1. 综合预测档案 (general)

**覆盖领域：**
- 🔥 社会热点 - 舆论事件推演
- 📈 财经趋势 - 股市、加密市场预测
- 🤖 科技动态 - AI/技术发展方向
- 🌍 国际形势 - 地缘政治影响分析

**预测轮次：** 30轮（平衡深度与成本）

### 2. 财经专项档案 (finance)

**覆盖领域：**
- 📊 股市走势 - A股/美股/港股预测
- 🪙 加密货币 - BTC/ETH等主流币趋势
- 🏠 房地产 - 房价走势分析
- 💹 宏观经济 - 政策影响推演

**预测轮次：** 50轮（深度分析）

### 3. 科技趋势档案 (tech)

**覆盖领域：**
- 🤖 AI发展 - 大模型、Agent技术演进
- 📱 产品发布 - 科技巨头新品预测
- 🚀 创业动态 - 独角兽估值走势
- 🔬 前沿技术 - 量子计算、生物科技进步

**预测轮次：** 40轮

### 4. 社会热点档案 (social)

**覆盖领域：**
- 🔥 突发新闻 - 重大事件实时推演
- 💼 企业危机 - 品牌危机公关模拟
- 🗳️ 政治事件 - 政策影响分析
- 🎭 娱乐八卦 - 明星事件热度预测

**预测轮次：** 25轮（快速响应）

### 5. 创意灵感档案 (creative)

**覆盖领域：**
- 📚 小说趋势 - 热门题材、IP衍生
- 🎬 影视预测 - 票房走势、口碑演变
- 🎮 游戏产业 - 新作发布、电竞趋势
- 🎨 内容创作 - 短视频、直播趋势

**预测轮次：** 35轮

---

## 工作流步骤

### Step 1: 档案选择

```
🎯 请选择预测档案：

1. 🔮 综合预测 - 多维度全景分析
2. 💰 财经专项 - 深度金融市场预测
3. 🤖 科技趋势 - AI与技术发展方向
4. 🔥 社会热点 - 舆论事件快速推演
5. 🎨 创意灵感 - 内容产业趋势预测
6. ⚙️ 自定义 - 设置特定参数

请输入序号 (1-6):
```

### Step 2: 数据源扫描

根据档案自动扫描：
- 热搜榜单（微博、百度、抖音）
- 财经数据（东方财富、CoinMarketCap）
- 科技资讯（GitHub Trending、TechCrunch）
- 新闻聚合（RSS订阅源）

### Step 3: 种子材料构建

提取 Top 5-10 热点事件，构建结构化种子材料：

```yaml
seed_material:
  event: "事件标题"
  timestamp: "发生时间"
  sources:
    - "来源1"
    - "来源2"
  key_actors:
    - "相关方1"
    - "相关方2"
  context: "背景信息"
  conflict: "核心矛盾点"
```

### Step 4: 并行预测推演

对每个热点事件执行：

```python
# 并行启动多个预测任务
for event in hot_events:
    simulation = await mirofish.predict(
        seed_material=event.to_text(),
        prediction_goal=profile.prediction_goal,
        rounds=profile.rounds,
        num_agents=auto_calculate(event.complexity)
    )
```

### Step 5: 报告生成与整合

生成统一格式的预测简报：

```markdown
# 🔮 每日预测简报 - [日期]

## 📊 执行摘要

| 事件 | 热度 | 预测置信度 | 关键趋势 |
|------|------|-----------|----------|
| 事件1 | 🔥🔥🔥 | 高 | 上升 |
| 事件2 | 🔥🔥 | 中 | 平稳 |

## 🔥 热点预测详情

### 1. [事件标题]
**预测目标**: ...
**关键发现**:
- 发现1
- 发现2
**趋势判断**: 📈 上升 / 📉 下降 / ➡️ 平稳
**风险提示**: ⚠️ ...

...

## 💡 跨领域关联分析

发现的热点关联：
- 关联1: [事件A] → [事件B]
- 关联2: [事件C] 与 [事件D] 共振

## 🎯 今日关注建议

1. **高优先级**: ...
2. **中优先级**: ...
3. **观察名单**: ...
```

### Step 6: 输出与存档

- 保存至 `~/Predictions/briefings/YYYY-MM-DD.md`
- 推送至用户指定渠道（可选）

---

## 快捷命令

### 启动特定档案

```bash
# 综合预测
mirofish briefing --profile general

# 财经专项
mirofish briefing --profile finance

# 科技趋势
mirofish briefing --profile tech

# 指定日期
mirofish briefing --date 2026-03-09

# 自定义数据源
mirofish briefing --source weibo,twitter,github
```

### 定时任务配置

```bash
# 每天早晨8点自动执行
0 8 * * * mirofish briefing --profile general --auto-save
```

---

## 配置示例

### 自定义档案

```yaml
# ~/.mirofish/profiles/my-custom.yaml
name: "自定义档案"
description: "针对特定领域的深度预测"
sources:
  - "https://rsshub.app/weibo/search/关键词"
  - "https://rsshub.app/zhihu/hotlist"
prediction_goal: "预测该领域未来7天的发展趋势"
rounds: 60
filters:
  min_heat: 1000
  max_events: 8
```

---

*Workflow Version: 1.0.0*
*Last Updated: 2026-03-09*
