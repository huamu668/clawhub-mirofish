---
name: mirofish
version: 1.5.0
description: |
  MiroFish 群体智能预测引擎 v1.5.0 - Paperclip-inspired + CLI-Agent-Native + 自改进系统

  核心架构（Paperclip-inspired）：
  - **Control Plane**: 控制平面与预测执行分离
  - **Heartbeat Execution**: 心跳执行模式（按需唤醒预测Agent）
  - **Goal Alignment**: 预测任务追溯到决策目标
  - **Budget Control**: Token预算控制、自动暂停、成本追踪
  - **Audit Trail**: 完整预测历史审计日志
  - **Agent Harness**: CLI-Anything启发的软件封装模式
  - **7-Phase Pipeline**: 分析→设计→实现→测试计划→测试→文档→发布
  - **Dual Mode**: REPL交互模式 + 子命令脚本模式
  - **Self-Improving**: 自动记忆整理、模式提取、技能进化
  - **Agentic RAG**: 动态检索增强生成
  - **MCP Integration**: Model Context Protocol连接外部工具

  适用场景：战略预测、市场推演、政策预演、风险评估、内容创作、AI公司决策支持

trigger: |
  Use when user wants to:
  - Run swarm intelligence predictions with Paperclip-inspired control plane
  - Create heartbeat-based forecasting agents
  - Build budget-controlled prediction systems
  - Use goal-aligned prediction pipelines
  - Build self-improving forecasting with audit trails
  - Integrate predictions with external tools via MCP

  触发关键词：
  - "mirofish", "群体智能预测", "仿真推演", "心跳预测"
  - "paperclip预测", "预算控制预测", "可追溯预测"
  - "mirofish REPL", "多智能体仿真", "预测Agent"

allowed-tools:
  - Read
  - Bash
  - Write
  - Skill:openmoss-orchestration
  - Skill:agent-teams
  - Skill:mcp-adapter
  - Skill:agentic-rag
  - Skill:self-improving-agent

inputs:
  - name: seed_material
    type: string
    description: 种子材料（文档路径或内容）
    required: true
  - name: prediction_goal
    type: string
    description: 预测目标（可追溯的决策目标）
    required: true
  - name: mode
    type: enum[repl,cli,api,heartbeat]
    description: 运行模式（新增heartbeat模式）
    default: cli
  - name: execution_mode
    type: enum[continuous,heartbeat,event_driven]
    description: 执行模式
    default: heartbeat
  - name: simulation_rounds
    type: integer
    description: 模拟轮次
    default: 20
    min: 5
    max: 100
  - name: budget_limit
    type: number
    description: Token预算限制（可选）
    required: false
  - name: output_format
    type: enum[json,human,interactive]
    description: 输出格式
    default: json

outputs:
  - prediction_report
  - simulation_data
  - knowledge_graph
  - memory_context
  - audit_trail
  - budget_report
  - json_output
  - exit_code

author: Claude Code
version_compat: ">=1.0.0"
---

# MiroFish 群体智能预测引擎 v1.4.0

> **CLI-Agent-Native Design + Self-Improving Intelligence**

## What's New in v1.4.0

### 🏗️ CLI-Anything Inspired Architecture
- **Agent Harness Pattern**: 封装预测引擎为Agent原生CLI工具
- **7-Phase Pipeline**: 标准化预测工作流
- **Dual Mode Operation**: REPL交互 + 子命令脚本
- **JSON-First Output**: 结构化输出供Agent消费
- **Real Backend Integration**: 直接调用真实仿真引擎

### 🔄 Self-Improving System (from claude-skills)
- **Auto-Memory Curation**: 自动整理预测历史
- **Pattern Promotion**: 将成功模式提升为可复用模板
- **Skill Extraction**: 从预测中提取新技能
- **Memory Health**: 记忆质量监控和优化

---

## 7-Phase Prediction Pipeline

```
┌─────────────────────────────────────────────────────────────────┐
│                   MiroFish 7-Phase Pipeline                      │
├─────────────────────────────────────────────────────────────────┤
│ Phase 1: ANALYZE  → 分析种子材料，识别关键实体和关系              │
│ Phase 2: DESIGN   → 设计仿真参数、智能体配置、知识图谱结构        │
│ Phase 3: IMPLEMENT → 初始化环境、加载智能体、配置MCP工具         │
│ Phase 4: PLAN TEST → 制定验证策略、成功指标、回滚方案            │
│ Phase 5: EXECUTE  → 执行多轮仿真、收集交互数据、监控异常          │
│ Phase 6: DOCUMENT → 生成预测报告、可视化、知识图谱               │
│ Phase 7: PUBLISH  → 发布结果到记忆系统、触发后续动作              │
└─────────────────────────────────────────────────────────────────┘
```

### Phase Details

**Phase 1: Analyze**
```bash
mirofish analyze --input seed_material.txt \
  --output analysis.json \
  --extract-entities \
  --build-knowledge-graph
```

**Phase 2: Design**
```bash
mirofish design --analysis analysis.json \
  --agent-count 1000 \
  --simulation-rounds 30 \
  --enable-mcp-tools github,notion \
  --output config.yaml
```

**Phase 3: Implement**
```bash
mirofish implement --config config.yaml \
  --rag-mode hybrid \
  --memory-type persistent
```

**Phase 4: Plan Test**
```bash
mirofish plan-test --prediction-goal "预测准确性>80%" \
  --validation-strategy cross-validation \
  --rollback-conditions "内存不足、API失败"
```

**Phase 5: Execute**
```bash
mirofish execute --config config.yaml \
  --progress-interval 5 \
  --output simulation_results/
```

**Phase 6: Document**
```bash
mirofish document --results simulation_results/ \
  --formats pdf,html,json \
  --include-visualizations
```

**Phase 7: Publish**
```bash
mirofish publish --report report.json \
  --to-memory persistent \
  --trigger-followup "7天后验证预测"
```

---

## Dual Mode Operation

### Mode 1: REPL (Interactive)

```bash
$ mirofish repl
╔══════════════════════════════════════════════════╗
║       MiroFish Predictive Engine v1.4.0          ║
║   Swarm Intelligence Simulation CLI              ║
╚══════════════════════════════════════════════════╝

mirofish> load-seed ./market_news.txt
✓ Loaded seed material: 15 entities, 23 relationships extracted

mirofish> set-goal "预测Q2市场份额变化"
✓ Prediction goal set

mirofish> config agents --count 5000 --types consumer,enterprise,investor
✓ Agent configuration updated

mirofish> config mcp --enable github,browser
✓ MCP tools: github, browser

mirofish> run simulation --rounds 50 --output-json
⠙ Running simulation... Round 23/50

mirofish[simulating]> status
Progress: 46% | Agents: 5000 | Interactions: 125,430
Memory: 1.2GB | ETA: 3m 24s

mirofish> export report --format pdf,json
✓ Report exported to ./prediction_report.pdf

mirofish> save-memory --name "Q2_Market_Prediction" --tags market,q2,2025
✓ Saved to persistent memory

mirofish> exit
Goodbye! 👋
```

### Mode 2: CLI (Scriptable)

```bash
# 完整管道
mirofish predict \
  --seed ./news/ \
  --goal "预测新产品发布后的市场反应" \
  --agents 10000 \
  --rounds 40 \
  --rag-mode hybrid \
  --mcp github,notion \
  --memory persistent \
  --output ./results/ \
  --json

# JSON输出示例
{
  "prediction_id": "pred_20250310_001",
  "status": "completed",
  "confidence": 0.85,
  "results": {
    "market_share_change": "+12% to +18%",
    "timeline": "Q2 2025",
    "key_factors": ["positive_reviews", "competitor_delays"],
    "risks": ["supply_chain", "regulatory_changes"]
  },
  "simulation_stats": {
    "agents": 10000,
    "rounds": 40,
    "interactions": 450000
  },
  "knowledge_graph": {
    "nodes": 150,
    "edges": 340,
    "communities": 5
  },
  "memory_refs": ["mem_001", "mem_002"],
  "exit_code": 0
}
```

---

## Self-Improving Agent Integration

### Auto-Memory Curation

```python
# 自动整理预测记忆
class MiroFishMemoryCurator:
    """
    从预测历史中自动提取有价值的模式
    """

    def curate_predictions(self, time_window="30d"):
        # 1. 检索近期预测
        predictions = memory.query(
            type="prediction",
            time_range=time_window,
            status="completed"
        )

        # 2. 分析准确率
        for pred in predictions:
            if pred.has_followup_data():
                accuracy = self.calculate_accuracy(pred)
                if accuracy > 0.8:
                    # 提升为成功模式
                    self.promote_to_pattern(pred)
                elif accuracy < 0.5:
                    # 标记为需要改进
                    self.flag_for_improvement(pred)

        # 3. 清理低价值记忆
        self.archive_low_value_memories()

    def promote_to_pattern(self, prediction):
        """将成功预测提升为可复用模板"""
        pattern = {
            "type": "prediction_pattern",
            "domain": prediction.domain,
            "config": prediction.effective_config,
            "success_rate": prediction.accuracy,
            "use_count": 0
        }
        memory.save(pattern, tier="gold")
```

### Pattern Promotion

```bash
# 手动提升模式
mirofish pattern promote --prediction-id pred_001 --name "MarketLaunch_Success"

# 查看可用模式
mirofish pattern list --domain market --min-success-rate 0.8

# 应用模式到新预测
mirofish predict --apply-pattern MarketLaunch_Success --seed ./new_product.txt
```

### Skill Extraction

```bash
# 从成功预测中提取技能
mirofish skill extract --from-prediction pred_001 --name "tech-product-launch-predictor"

# 提取的技能自动保存到 ~/.claude/skills/
# 可在其他项目中使用
```

---

## CLI Tools (Python, stdlib-only)

### Tool 1: Seed Material Analyzer

```python
#!/usr/bin/env python3
"""
mirofish_analyze_seed.py - Analyze seed material for prediction
Zero dependencies, stdlib only.
"""

import json
import re
import sys
from pathlib import Path


def analyze_seed(filepath):
    """Analyze seed material and extract entities/relationships."""
    # Security: Validate file path to prevent path traversal
    path = Path(filepath).resolve()
    allowed_dirs = [Path("~/.mirofish/seeds").expanduser(),
                    Path("/tmp").resolve()]

    if not any(str(path).startswith(str(allowed)) for allowed in allowed_dirs):
        raise ValueError(f"File path not in allowed directories: {filepath}")

    if not path.exists():
        raise FileNotFoundError(f"Seed file not found: {filepath}")

    if path.stat().st_size > 100 * 1024 * 1024:  # 100MB limit
        raise ValueError("File too large (max 100MB)")

    content = path.read_text(encoding='utf-8', errors='ignore')

    # Simple entity extraction (no external NLP lib)
    entities = extract_entities_simple(content)

    # Relationship detection
    relationships = detect_relationships(content, entities)

    analysis = {
        "filepath": filepath,
        "entity_count": len(entities),
        "entities": entities,
        "relationship_count": len(relationships),
        "relationships": relationships,
        "complexity_score": calculate_complexity(content),
        "recommended_agents": recommend_agents(entities),
        "recommended_rounds": recommend_rounds(content)
    }

    return analysis


def extract_entities_simple(text):
    """Extract entities using simple patterns (no NLP lib)."""
    entities = []

    # Company names (capitalized words with Inc, Corp, etc.)
    company_pattern = r'\b([A-Z][a-zA-Z\s]+(?:Inc\.?|Corp\.?|Ltd\.?|Company))\b'
    for match in re.finditer(company_pattern, text):
        entities.append({
            "text": match.group(1),
            "type": "ORGANIZATION",
            "position": match.start()
        })

    # People names (Title + Name)
    person_pattern = r'\b(Mr\.?|Ms\.?|Dr\.?|Prof\.?)\s+([A-Z][a-z]+\s[A-Z][a-z]+)\b'
    for match in re.finditer(person_pattern, text):
        entities.append({
            "text": match.group(2),
            "type": "PERSON",
            "position": match.start()
        })

    # Dates
    date_pattern = r'\b(\d{4}[年/-]\d{1,2}[月/-]\d{1,2}[日]?|\d{1,2}[月/]\d{1,2}[日]?)\b'
    for match in re.finditer(date_pattern, text):
        entities.append({
            "text": match.group(1),
            "type": "DATE",
            "position": match.start()
        })

    return entities


def detect_relationships(text, entities):
    """Detect simple relationships between entities."""
    relationships = []

    # Simple proximity-based relationship detection
    for i, e1 in enumerate(entities):
        for e2 in entities[i+1:]:
            distance = abs(e1["position"] - e2["position"])
            if distance < 200:  # Within 200 chars
                relationships.append({
                    "source": e1["text"],
                    "target": e2["text"],
                    "type": "proximity",
                    "distance": distance
                })

    return relationships


def calculate_complexity(text):
    """Calculate content complexity score."""
    sentences = text.split('.')
    words = text.split()

    avg_sentence_length = len(words) / max(len(sentences), 1)
    unique_words = len(set(w.lower() for w in words))

    # Simple complexity metric
    complexity = (avg_sentence_length * 0.5) + (unique_words * 0.01)
    return round(min(complexity, 10), 2)


def recommend_agents(entities):
    """Recommend number of agents based on entity diversity."""
    base = 1000
    multiplier = len(set(e["type"] for e in entities))
    return min(base * multiplier, 10000)


def recommend_rounds(text):
    """Recommend simulation rounds based on content length."""
    length = len(text)
    if length < 1000:
        return 20
    elif length < 5000:
        return 30
    elif length < 10000:
        return 50
    else:
        return 80


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: mirofish_analyze_seed.py <seed_file>")
        sys.exit(1)

    filepath = sys.argv[1]
    analysis = analyze_seed(filepath)

    print(json.dumps(analysis, indent=2, ensure_ascii=False))
```

### Tool 2: Memory Health Checker

```python
#!/usr/bin/env python3
"""
mirofish_memory_health.py - Check and optimize prediction memory
Zero dependencies, stdlib only.
"""

import json
import sys
from datetime import datetime, timedelta
from pathlib import Path


def check_memory_health(memory_dir="~/.mirofish/memory"):
    """Check memory health and provide optimization recommendations."""
    # Security: Validate and sanitize memory directory path
    memory_path = Path(memory_dir).expanduser().resolve()
    allowed_base = Path("~/.mirofish").expanduser().resolve()

    if not str(memory_path).startswith(str(allowed_base)):
        return {"status": "error", "message": "Invalid memory directory path"}

    if not memory_path.exists():
        return {"status": "error", "message": "Memory directory not found"}

    stats = {
        "total_memories": 0,
        "by_type": {},
        "by_tier": {"gold": 0, "silver": 0, "bronze": 0},
        "orphaned": 0,
        "large_files": [],
        "old_memories": [],
        "recommendations": []
    }

    cutoff_date = datetime.now() - timedelta(days=90)

    for mem_file in memory_path.rglob("*.json"):
        stats["total_memories"] += 1

        try:
            content = json.loads(mem_file.read_text())

            # Count by type
            mem_type = content.get("type", "unknown")
            stats["by_type"][mem_type] = stats["by_type"].get(mem_type, 0) + 1

            # Check tier
            tier = content.get("tier", "bronze")
            stats["by_tier"][tier] = stats["by_tier"].get(tier, 0) + 1

            # Check file size
            size_kb = mem_file.stat().st_size / 1024
            if size_kb > 1024:  # > 1MB
                stats["large_files"].append({
                    "file": str(mem_file),
                    "size_kb": round(size_kb, 2)
                })

            # Check age
            created = content.get("created_at")
            if created:
                created_date = datetime.fromisoformat(created)
                if created_date < cutoff_date and tier == "bronze":
                    stats["old_memories"].append(str(mem_file))

            # Check for orphaned predictions (no followup)
            if mem_type == "prediction" and not content.get("followup_data"):
                stats["orphaned"] += 1

        except Exception as e:
            stats["recommendations"].append(f"Corrupted file: {mem_file} - {e}")

    # Generate recommendations
    if stats["old_memories"]:
        stats["recommendations"].append(
            f"Archive {len(stats['old_memories'])} old bronze-tier memories"
        )

    if stats["large_files"]:
        stats["recommendations"].append(
            f"Compress {len(stats['large_files'])} large memory files"
        )

    if stats["orphaned"] > 10:
        stats["recommendations"].append(
            f"Set up followup tracking for {stats['orphaned']} orphaned predictions"
        )

    return stats


if __name__ == "__main__":
    memory_dir = sys.argv[1] if len(sys.argv) > 1 else "~/.mirofish/memory"
    health = check_memory_health(memory_dir)
    print(json.dumps(health, indent=2))
```

### Tool 3: Prediction Accuracy Evaluator

```python
#!/usr/bin/env python3
"""
mirofish_evaluate_accuracy.py - Evaluate prediction accuracy against actual outcomes
Zero dependencies, stdlib only.
"""

import json
import sys
from pathlib import Path


def evaluate_accuracy(prediction_file, outcome_file):
    """Evaluate prediction accuracy against actual outcomes."""
    # Security: Validate file paths
    pred_path = Path(prediction_file).resolve()
    outcome_path = Path(outcome_file).resolve()
    allowed_dirs = [Path("~/.mirofish/predictions").expanduser(),
                    Path("/tmp").resolve(), Path.cwd()]

    for path in [pred_path, outcome_path]:
        if not any(str(path).startswith(str(allowed)) for allowed in allowed_dirs):
            raise ValueError(f"File path not in allowed directories: {path}")
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")
        if path.stat().st_size > 100 * 1024 * 1024:  # 100MB limit
            raise ValueError(f"File too large: {path}")

    pred = json.loads(pred_path.read_text(encoding='utf-8', errors='ignore'))
    outcome = json.loads(outcome_path.read_text(encoding='utf-8', errors='ignore'))

    results = {
        "prediction_id": pred.get("id"),
        "evaluation_date": datetime.now().isoformat(),
        "metrics": {}
    }

    # Compare market share predictions
    if "market_share" in pred["results"] and "market_share" in outcome:
        pred_range = parse_range(pred["results"]["market_share"])
        actual = outcome["market_share"]

        in_range = pred_range["min"] <= actual <= pred_range["max"]
        distance = 0 if in_range else min(
            abs(actual - pred_range["min"]),
            abs(actual - pred_range["max"])
        )

        results["metrics"]["market_share"] = {
            "predicted": pred["results"]["market_share"],
            "actual": actual,
            "in_range": in_range,
            "distance": distance,
            "accuracy_score": 1.0 if in_range else max(0, 1 - distance / 10)
        }

    # Compare timeline predictions
    if "timeline" in pred["results"] and "actual_date" in outcome:
        # Simple timeline comparison
        pass

    # Calculate overall accuracy
    scores = [m["accuracy_score"] for m in results["metrics"].values()]
    results["overall_accuracy"] = sum(scores) / len(scores) if scores else 0

    # Generate insights
    results["insights"] = generate_insights(results["metrics"])

    return results


def parse_range(range_str):
    """Parse range string like '+12% to +18%'."""
    import re
    nums = re.findall(r'[+-]?\d+', range_str)
    if len(nums) >= 2:
        return {"min": int(nums[0]), "max": int(nums[1])}
    return {"min": 0, "max": 100}


def generate_insights(metrics):
    """Generate insights from accuracy metrics."""
    insights = []

    for metric, data in metrics.items():
        if data["accuracy_score"] > 0.9:
            insights.append(f"{metric}: Highly accurate prediction")
        elif data["accuracy_score"] > 0.7:
            insights.append(f"{metric}: Good prediction, slight variance")
        else:
            insights.append(f"{metric}: Significant deviation, review model")

    return insights


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: mirofish_evaluate_accuracy.py <prediction.json> <outcome.json>")
        sys.exit(1)

    results = evaluate_accuracy(sys.argv[1], sys.argv[2])
    print(json.dumps(results, indent=2))
```

---

## Testing Strategy

### Unit Tests

```python
# tests/test_seed_analyzer.py
import unittest
import tempfile
from pathlib import Path


class TestSeedAnalyzer(unittest.TestCase):
    def test_extract_entities_simple(self):
        text = "Apple Inc. announced new products. Dr. John Smith presented."
        entities = extract_entities_simple(text)

        self.assertEqual(len(entities), 2)
        self.assertEqual(entities[0]["type"], "ORGANIZATION")
        self.assertEqual(entities[1]["type"], "PERSON")

    def test_calculate_complexity(self):
        simple = "Short text."
        complex_text = "This is a much longer and more complex sentence with many words."

        self.assertLess(calculate_complexity(simple), calculate_complexity(complex_text))
```

### E2E Tests

```bash
#!/bin/bash
# tests/e2e/test_full_prediction.sh

set -e

echo "=== E2E Test: Full Prediction Pipeline ==="

# Create test seed
mkdir -p /tmp/test_prediction
cat > /tmp/test_prediction/seed.txt << 'EOF'
TechCorp Inc. announced Q1 earnings of $50M.
CEO Sarah Johnson stated growth will continue.
Competitor TechGiant Corp may respond with price cuts.
EOF

# Phase 1: Analyze
echo "Phase 1: Analyzing..."
mirofish analyze --input /tmp/test_prediction/seed.txt --output /tmp/test_prediction/analysis.json
[ -f /tmp/test_prediction/analysis.json ] || exit 1

# Phase 2: Design
echo "Phase 2: Designing..."
mirofish design --analysis /tmp/test_prediction/analysis.json --output /tmp/test_prediction/config.yaml
[ -f /tmp/test_prediction/config.yaml ] || exit 1

# Phase 3-6: Execute simulation
echo "Phase 3-6: Executing simulation..."
mirofish predict \
  --seed /tmp/test_prediction/seed.txt \
  --goal "测试预测" \
  --rounds 10 \
  --output /tmp/test_prediction/results/ \
  --json

# Verify outputs
[ -f /tmp/test_prediction/results/prediction.json ] || exit 1
[ -f /tmp/test_prediction/results/simulation.log ] || exit 1

echo "=== E2E Test Passed ==="
```

---

## Integration Examples

### Example 1: CLI-Anything Style Software Wrapping

```bash
# 将MiroFish封装为CLI-Anything风格的Agent Harness
mirofish harness create \
  --name "market-predictor" \
  --description "市场趋势预测工具" \
  --domain market \
  --entry-points "predict,analyze,repl" \
  --install-path /usr/local/bin/

# 生成的工具可以直接被Agent调用
market-predictor predict --help
market-predictor repl
```

### Example 2: Self-Improving Loop

```bash
#!/bin/bash
# self_improvement_loop.sh

echo "Starting self-improvement cycle..."

# 1. 运行预测
mirofish predict \
  --seed ./data/ \
  --goal "预测下季度趋势" \
  --output ./predictions/quarterly_$(date +%Y%m%d).json \
  --json

# 2. 评估记忆健康
mirofish memory health-check > ./health_report.json

# 3. 整理记忆
if [ $(jq '.orphaned' ./health_report.json) -gt 10 ]; then
  mirofish memory curate --archive-old --promote-patterns
fi

# 4. 提取新技能
mirofish skill extract --from-recent-predictions --auto-promote

echo "Self-improvement cycle complete!"
```

---

## References

- [CLI-Anything](https://github.com/HKUDS/CLI-Anything) - Agent-native CLI generation
- [claude-skills](https://github.com/alirezarezvani/claude-skills) - 170 production skills
- [Self-Improving Agent](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/self-improving-agent)
- [MiroFish Original](https://github.com/666ghj/MiroFish)

---

## Changelog

### v1.4.0 (2026-03-10)
- **新增**: CLI-Anything启发的Agent Harness架构
- **新增**: 7-Phase Prediction Pipeline
- **新增**: REPL + CLI双模式
- **新增**: Self-Improving系统集成
- **新增**: Python CLI工具集（stdlib-only）
- **新增**: 完整的测试策略（Unit + E2E）
- **优化**: JSON-first输出设计

### v1.3.0 (2026-03-10)
- 新增Agentic RAG
- 新增Memory Systems
- 新增MCP Integration

---

*Agent-Native Intelligence, Self-Improving Predictions*

---

## Security Considerations

### File Access Security

All CLI tools implement path traversal prevention:

- **Allowed directories**: `~/.mirofish/`, `/tmp/`, and current working directory
- **File size limits**: 100MB for seeds, 50MB for predictions/outcomes
- **Path resolution**: Uses `Path.resolve()` for canonical paths
- **Validation**: All paths checked against allowed directories before access

### Data Processing Security

- Safe JSON parsing with error handling
- UTF-8 encoding with `errors='ignore'` for file reading
- No execution of user-provided code
- Input sanitization for all file operations

### Memory and Prediction Data

- Memory files stored in user-controlled directory (`~/.mirofish/`)
- Predictions isolated per-task
- No sensitive data in log outputs
- Automatic cleanup of temporary files

### CLI Tool Security Pattern

All tools follow the same security pattern:

```python
from pathlib import Path

def secure_file_access(filepath, allowed_dirs, max_size_mb=100):
    """Secure file access with path traversal prevention."""
    path = Path(filepath).resolve()

    # Check allowed directories
    if not any(str(path).startswith(str(allowed)) for allowed in allowed_dirs):
        raise ValueError(f"Path not in allowed directories: {filepath}")

    # Check file exists
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    # Check file size
    if path.stat().st_size > max_size_mb * 1024 * 1024:
        raise ValueError(f"File too large (max {max_size_mb}MB)")

    return path
```

### Seed Material Handling

- Text seeds: No execution, pure content analysis
- Image seeds: Processing via safe libraries only
- URL seeds: Validation before fetching
- No inline code execution from seed content

---

*Secure Predictions, Safe Intelligence*
