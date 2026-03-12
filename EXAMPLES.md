# MiroFish Skill 使用示例

## 快速开始

### 1. 启动 MiroFish 服务

```bash
# 克隆仓库
git clone https://github.com/666ghj/MiroFish.git
cd MiroFish

# 配置环境变量
cp .env.example .env
# 编辑 .env 填入 API 密钥

# 启动服务
npm run setup:all
npm run dev
```

服务启动后：
- 前端界面：http://localhost:3000
- API 服务：http://localhost:5001

### 2. 使用 Skill 进行预测

#### 示例 1：舆情事件推演

```
用户：用 MiroFish 预测这个新闻事件的后续发展

Agent：
1. 检查服务状态
2. 上传材料构建图谱
3. 配置预测参数
4. 启动多轮模拟
5. 生成预测报告
```

**预期输出：**
```json
{
  "prediction_summary": "预测摘要",
  "key_findings": ["关键发现1", "关键发现2"],
  "trend_analysis": "趋势分析",
  "risk_factors": ["风险1", "风险2"],
  "recommended_actions": ["建议1", "建议2"]
}
```

#### 示例 2：小说结局推演

```
用户：基于这个小说片段，推演可能的结局走向

Agent：
1. 分析人物关系
2. 构建故事图谱
3. 配置角色智能体
4. 模拟情节演化
5. 生成结局预测
```

#### 示例 3：市场趋势预测

```
用户：模拟这个新产品发布后的市场反应

Agent：
1. 上传产品资料
2. 配置消费者智能体
3. 设置竞争环境
4. 模拟市场演化
5. 输出预测报告
```

### 3. 使用 Python 脚本直接调用

```python
from mirofish_helper import MiroFishClient, run_prediction

# 方式 1：使用封装好的完整流程
with open('news.txt', 'r') as f:
    seed_text = f.read()

result = run_prediction(
    seed_text=seed_text,
    goal="预测舆情走向",
    rounds=30
)

# 方式 2：分步调用 API
client = MiroFishClient()

# 上传材料
graph = client.upload_seed_material(
    text="材料内容",
    graph_name="任务名称"
)

# 启动模拟
sim = client.start_simulation(
    graph_id=graph["data"]["graph_id"],
    rounds=20,
    prediction_goal="预测目标"
)

# 获取报告
report = client.generate_report(
    simulation_id=sim["data"]["simulation_id"]
)
```

### 4. 命令行使用

```bash
# 进入 skill 目录
cd ~/.claude/skills/mirofish

# 创建种子文件
echo "新闻材料内容..." > seed.txt

# 运行预测
python mirofish_helper.py seed.txt "预测舆情走向" 30
```

## 参数说明

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| rounds | int | 20 | 模拟轮次，建议 10-40 |
| num_agents | int | auto | 智能体数量，自动计算 |
| prediction_goal | string | - | 预测目标描述 |
| format | string | "structured" | 报告格式 |

## 注意事项

1. **API 密钥配置**
   - LLM_API_KEY：推荐阿里百炼 qwen-plus
   - ZEP_API_KEY：用于智能体记忆存储

2. **资源消耗**
   - 每轮模拟消耗 LLM tokens
   - 大规模模拟前确认额度充足

3. **最佳实践**
   - 先进行小规模测试（≤20轮）
   - 种子材料越详细预测越准确
   - 明确预测目标，避免过于宽泛

## 故障排除

| 问题 | 解决方案 |
|------|----------|
| 服务无法启动 | 检查 Node.js (18+) 和 Python (3.11-3.12) |
| API 调用失败 | 确认 .env 配置正确 |
| 模拟卡顿 | 减少轮次或智能体数量 |
| 内存不足 | 增加系统内存或关闭其他应用 |
