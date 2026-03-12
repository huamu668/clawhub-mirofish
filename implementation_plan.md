# Implementation Plan: 自动化每日预测简报

> 实现全自动化的每日热点扫描与预测简报生成
> 灵感来自 news-aggregator-skill 的自动化架构

---

## 目标 (Objective)

构建一个全自动化的预测简报系统，能够：
1. 每日定时扫描多源热点信息
2. 自动构建种子材料
3. 并行执行多场景预测推演
4. 生成统一格式的预测报告
5. 自动保存并推送至用户指定渠道

---

## 阶段一: 基础设施 (Week 1)

### 1.1 数据源集成模块

**任务**: 集成多个数据源API

```python
# data_sources/__init__.py
class DataSourceManager:
    """多数据源管理器"""

    SOURCES = {
        'weibo_hot': WeiboHotSearch(),
        'baidu_hot': BaiduHotSearch(),
        'zhihu_hot': ZhihuHotList(),
        'github_trending': GithubTrending(),
        'twitter_trending': TwitterTrending(),
        'news_rss': RSSAggregator(),
    }

    async def fetch_all(self, profile: str) -> List[HotEvent]:
        """根据档案获取热点数据"""
        sources = self._get_sources_for_profile(profile)
        tasks = [s.fetch() for s in sources]
        results = await asyncio.gather(*tasks)
        return self._merge_and_rank(results)
```

**数据源列表**:
- [ ] 微博热搜 API
- [ ] 百度热搜 API
- [ ] 知乎热榜 API
- [ ] GitHub Trending API
- [ ] Twitter Trending API (可选)
- [ ] RSS 聚合器 (新闻源)

**检查点**:
- [ ] 每个数据源独立测试通过
- [ ] 异常处理和重试机制
- [ ] 数据格式统一

### 1.2 种子材料构建器

**任务**: 将原始数据转换为结构化种子材料

```python
# seed_builder.py
class SeedMaterialBuilder:
    """种子材料构建器"""

    def build(self, event: HotEvent) -> SeedMaterial:
        """构建标准格式的种子材料"""
        return SeedMaterial(
            title=event.title,
            timestamp=event.timestamp,
            sources=event.sources,
            key_actors=self._extract_actors(event),
            context=self._enrich_context(event),
            conflict=self._identify_conflict(event),
            raw_text=self._format_text(event)
        )

    def _enrich_context(self, event: HotEvent) -> str:
        """通过搜索补充背景信息"""
        # 搜索相关历史事件
        # 整合背景知识
        pass
```

**检查点**:
- [ ] 实体识别准确率 > 80%
- [ ] 背景信息自动补充
- [ ] 种子材料质量评分

### 1.3 档案配置系统

**任务**: 实现可配置的预测档案

```yaml
# profiles/general.yaml
name: "综合预测"
description: "多维度全景分析"
version: "1.0.0"

data_sources:
  - weibo_hot
  - baidu_hot
  - zhihu_hot
  - github_trending

prediction:
  goal: "预测热点事件的后续发展及影响"
  rounds: 30
  num_agents: auto
  output_format: "report"

filters:
  min_heat: 1000
  max_events: 8
  exclude_keywords:
    - "广告"
    - "推广"

schedule:
  cron: "0 8 * * *"  # 每天8点
  timezone: "Asia/Shanghai"
```

**检查点**:
- [ ] YAML配置文件解析
- [ ] 档案验证机制
- [ ] 默认档案预置

---

## 阶段二: 核心引擎 (Week 2)

### 2.1 MiroFish API 客户端

**任务**: 封装 MiroFish HTTP API

```python
# mirofish_client.py
class MiroFishClient:
    """MiroFish API 客户端"""

    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url
        self.api_key = api_key

    async def create_graph(self, material: SeedMaterial) -> str:
        """上传种子材料，返回graph_id"""
        pass

    async def start_simulation(
        self,
        graph_id: str,
        goal: str,
        rounds: int,
        num_agents: int
    ) -> str:
        """启动模拟，返回simulation_id"""
        pass

    async def get_status(self, simulation_id: str) -> SimulationStatus:
        """获取模拟状态"""
        pass

    async def generate_report(
        self,
        simulation_id: str
    ) -> PredictionReport:
        """生成预测报告"""
        pass
```

**检查点**:
- [ ] API封装完整
- [ ] 错误处理机制
- [ ] 自动重试逻辑

### 2.2 并行预测调度器

**任务**: 实现高效的并行预测调度

```python
# scheduler.py
class ParallelPredictionScheduler:
    """并行预测调度器"""

    def __init__(self, max_workers: int = 5):
        self.max_workers = max_workers
        self.client = MiroFishClient()

    async def run_predictions(
        self,
        events: List[HotEvent],
        profile: Profile
    ) -> List[PredictionResult]:
        """并行执行多个预测任务"""
        semaphore = asyncio.Semaphore(self.max_workers)

        async def predict_one(event: HotEvent) -> PredictionResult:
            async with semaphore:
                # 1. 构建种子材料
                material = self.builder.build(event)

                # 2. 创建图谱
                graph_id = await self.client.create_graph(material)

                # 3. 启动模拟
                sim_id = await self.client.start_simulation(
                    graph_id=graph_id,
                    goal=profile.prediction_goal,
                    rounds=profile.rounds,
                    num_agents=self._calculate_agents(event)
                )

                # 4. 等待完成
                report = await self._wait_for_completion(sim_id)

                return PredictionResult(event=event, report=report)

        tasks = [predict_one(e) for e in events]
        return await asyncio.gather(*tasks)
```

**检查点**:
- [ ] 并发控制机制
- [ ] 进度实时反馈
- [ ] 失败任务重试

### 2.3 报告生成器

**任务**: 统一格式的报告生成

```python
# report_generator.py
class BriefingReportGenerator:
    """简报报告生成器"""

    def generate(
        self,
        results: List[PredictionResult],
        profile: Profile
    ) -> str:
        """生成Markdown格式的预测简报"""
        sections = [
            self._generate_header(),
            self._generate_summary(results),
            self._generate_details(results),
            self._generate_correlation_analysis(results),
            self._generate_recommendations(results),
        ]
        return "\n\n".join(sections)
```

**检查点**:
- [ ] 报告模板美观
- [ ] 数据可视化（图表）
- [ ] 多格式输出（MD/PDF）

---

## 阶段三: 自动化系统 (Week 3)

### 3.1 定时任务系统

**任务**: 基于Cron的定时执行

```python
# scheduler/cron_job.py
from apscheduler.schedulers.asyncio import AsyncIOScheduler

class DailyBriefingJob:
    """每日简报定时任务"""

    def __init__(self):
        self.scheduler = AsyncIOScheduler()

    def schedule(self, profile: str, cron_expr: str):
        """调度定时任务"""
        self.scheduler.add_job(
            self._run_briefing,
            trigger=CronTrigger.from_crontab(cron_expr),
            args=[profile],
            id=f"briefing_{profile}",
            replace_existing=True
        )

    async def _run_briefing(self, profile: str):
        """执行简报任务"""
        logger.info(f"Starting daily briefing for profile: {profile}")

        try:
            # 1. 获取热点
            events = await self._fetch_hot_events(profile)

            # 2. 执行预测
            results = await self.scheduler.run_predictions(events, profile)

            # 3. 生成报告
            report = self.report_generator.generate(results, profile)

            # 4. 保存和推送
            await self._save_and_deliver(report, profile)

        except Exception as e:
            logger.error(f"Briefing failed: {e}")
            await self._notify_error(e)
```

**检查点**:
- [ ] Cron表达式解析
- [ ] 任务持久化
- [ ] 失败告警机制

### 3.2 多通道推送

**任务**: 支持多种推送渠道

```python
# notifiers/__init__.py
class NotificationManager:
    """通知管理器"""

    CHANNELS = {
        'telegram': TelegramNotifier(),
        'email': EmailNotifier(),
        'webhook': WebhookNotifier(),
        'slack': SlackNotifier(),
    }

    async def notify(self, report: str, channels: List[str]):
        """向多个渠道推送报告"""
        tasks = []
        for channel in channels:
            notifier = self.CHANNELS.get(channel)
            if notifier:
                tasks.append(notifier.send(report))
        await asyncio.gather(*tasks)
```

**检查点**:
- [ ] Telegram Bot推送
- [ ] 邮件推送
- [ ] Webhook回调

### 3.3 任务状态监控

**任务**: 实时监控任务执行状态

```python
# monitoring.py
class TaskMonitor:
    """任务监控器"""

    def __init__(self):
        self.metrics = PrometheusMetrics()

    def record_prediction(self, result: PredictionResult):
        """记录预测指标"""
        self.metrics.prediction_count.inc()
        self.metrics.prediction_duration.observe(result.duration)
        self.metrics.prediction_cost.observe(result.cost)

    def get_dashboard(self) -> Dict:
        """获取监控面板数据"""
        return {
            'today_predictions': self.metrics.get_count_today(),
            'success_rate': self.metrics.get_success_rate(),
            'average_cost': self.metrics.get_average_cost(),
            'pending_tasks': self.metrics.get_pending_count(),
        }
```

**检查点**:
- [ ] 指标收集
- [ ] 监控面板
- [ ] 告警规则

---

## 阶段四: 优化与扩展 (Week 4)

### 4.1 智能缓存系统

**任务**: 避免重复预测相似事件

```python
# cache.py
class PredictionCache:
    """预测缓存系统"""

    def __init__(self, redis_client):
        self.redis = redis_client

    async def get_cached(self, event: HotEvent) -> Optional[PredictionResult]:
        """获取缓存的预测结果"""
        key = self._generate_key(event)
        cached = await self.redis.get(key)
        if cached:
            result = PredictionResult.from_json(cached)
            if not self._is_stale(result):
                return result
        return None

    def _generate_key(self, event: HotEvent) -> str:
        """生成缓存键（基于事件指纹）"""
        fingerprint = hashlib.sha256(
            event.title.encode()
        ).hexdigest()[:16]
        return f"prediction:{fingerprint}"
```

### 4.2 增量更新机制

**任务**: 仅对新事件进行预测

```python
# incremental.py
class IncrementalPredictor:
    """增量预测器"""

    async def predict_incremental(
        self,
        profile: Profile
    ) -> List[PredictionResult]:
        """仅预测新增或变化的事件"""
        # 1. 获取当前热点
        current_events = await self._fetch_current(profile)

        # 2. 获取上次预测记录
        last_events = await self._get_last_predictions(profile)

        # 3. 找出新增或热度变化大的事件
        new_events = self._find_new_or_changed(current_events, last_events)

        # 4. 仅对这些事件进行预测
        return await self.scheduler.run_predictions(new_events, profile)
```

### 4.3 用户反馈闭环

**任务**: 收集反馈优化预测

```python
# feedback.py
class FeedbackCollector:
    """反馈收集器"""

    async def collect_feedback(
        self,
        prediction_id: str,
        actual_outcome: str,
        accuracy_score: int  # 1-5
    ):
        """收集预测准确度反馈"""
        await self.db.store_feedback(
            prediction_id=prediction_id,
            actual=actual_outcome,
            score=accuracy_score
        )

    async def analyze_accuracy(self) -> Dict:
        """分析预测准确度"""
        return {
            'overall_accuracy': await self._calculate_accuracy(),
            'by_profile': await self._accuracy_by_profile(),
            'by_event_type': await self._accuracy_by_type(),
        }
```

---

## 技术架构

```
┌─────────────────────────────────────────────────────────────┐
│                        用户接口层                            │
├─────────────────────────────────────────────────────────────┤
│  CLI  │  Web API  │  Telegram Bot  │  定时任务              │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                        业务逻辑层                            │
├─────────────────────────────────────────────────────────────┤
│  档案管理  │  数据源集成  │  种子构建  │  报告生成           │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                        核心引擎层                            │
├─────────────────────────────────────────────────────────────┤
│  并行调度器  │  MiroFish Client  │  缓存系统  │  监控        │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                        基础设施层                            │
├─────────────────────────────────────────────────────────────┤
│  Redis  │  PostgreSQL  │  Prometheus  │  Docker            │
└─────────────────────────────────────────────────────────────┘
```

---

## 部署方案

### Docker Compose 配置

```yaml
# docker-compose.yml
version: '3.8'

services:
  mirofish-briefing:
    build: .
    environment:
      - MIROFISH_API_URL=${MIROFISH_API_URL}
      - MIROFISH_API_KEY=${MIROFISH_API_KEY}
      - REDIS_URL=redis://redis:6379
      - DB_URL=postgresql://postgres:password@db:5432/mirofish
    volumes:
      - ./profiles:/app/profiles
      - ./reports:/app/reports
    depends_on:
      - redis
      - db

  redis:
    image: redis:alpine

  db:
    image: postgres:15
    environment:
      POSTGRES_PASSWORD: password
      POSTGRES_DB: mirofish

  scheduler:
    build: .
    command: python -m mirofish_briefing.scheduler
    environment:
      - MIROFISH_API_URL=${MIROFISH_API_URL}
    depends_on:
      - redis
```

---

## 成功指标

| 指标 | 目标值 |
|------|--------|
| 每日任务成功率 | > 95% |
| 平均预测耗时 | < 10分钟/事件 |
| 缓存命中率 | > 30% |
| 预测准确度评分 | > 3.5/5 |
| 系统可用性 | > 99% |

---

## 风险与缓解

| 风险 | 影响 | 缓解措施 |
|------|------|----------|
| MiroFish服务不可用 | 高 | 实现降级策略，使用本地模型 |
| API积分耗尽 | 中 | 监控余额，提前告警，自动暂停 |
| 数据源失效 | 中 | 多源冗余，自动切换 |
| 预测成本过高 | 中 | 智能缓存，增量更新 |

---

## 下一步行动

1. **立即**: 设置项目仓库，初始化代码结构
2. **本周**: 完成数据源集成模块
3. **下周**: 实现MiroFish API客户端
4. **月底**: 完成端到端测试

---

*Plan Version: 1.0.0*
*Created: 2026-03-09*
*Estimated Duration: 4 weeks*
