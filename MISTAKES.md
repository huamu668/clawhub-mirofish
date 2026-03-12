# 📝 MISTAKES.md - 错误日志与学习

> 记录开发和使用过程中的错误、根因分析及修复方案
> 遵循新闻聚合技能的最佳实践

---

## 📌 Issue: 视频生成超时失败 (2026-03-09)

### 1. The Error (错误现场)
- **Problem**: 使用剪映小云雀生成8个视频片段时，所有任务都超时失败，未能自动下载
- **My Code**:
  ```bash
  python3 jianying_worker.py \
    --prompt "A 70-year-old Chinese empress..." \
    --duration 10s \
    --model "Seedance 2.0"
  ```
- **The Result**: 10分钟后超时，输出目录为空，0个视频下载成功

### 2. The Root Cause (根本原因)
- **Timeout Too Short**: 脚本默认10分钟超时，但实际视频生成需要15-30分钟
- **Queue Waiting**: 剪映平台生成队列长，脚本退出时视频仍在排队中
- **Async Download**: 视频生成和下载是异步的，脚本轮询机制不够 robust
- **No Fallback**: 没有重试机制或手动下载指导

### 3. The Fix (修复方案)
- **Extend Timeout**: 将超时时间设置为30分钟或更长
  ```bash
  --timeout 1800  # 30分钟
  ```
- **Background Mode**: 使用后台模式提交任务，不等待完成
  ```bash
  nohup python3 jianying_worker.py ... &
  ```
- **Manual Download Guide**: 提供手动从剪映平台下载的详细步骤
- **Alternative Tools**: 准备替代方案（Stable Video Diffusion等）

### 4. Lessons Learned (教训)
1. **Don't Trust Default Timeouts**: 视频生成、模型训练等任务的默认超时往往不够
2. **Async Pattern**: 对于长时间运行的任务，使用"提交→轮询→下载"异步模式
3. **User Guidance**: 当自动化失败时，提供清晰的手动操作指南
4. **Always Have Plan B**: 准备备用工具或方案

---

## 📌 Issue: Git Clone 网络失败 (2026-03-09)

### 1. The Error (错误现场)
- **Problem**: 克隆 wshobson/agents 仓库时网络超时
- **My Code**:
  ```bash
  git clone https://github.com/wshobson/agents.git
  ```
- **The Result**: `fatal: unable to access 'https://github.com/wshobson/agents.git/': Empty reply from server`

### 2. The Root Cause (根本原因)
- **Network Instability**: GitHub访问不稳定，特别是在中国大陆网络环境
- **Protocol Limitation**: HTTPS协议在某些网络环境下受限
- **No Retry Logic**: 没有自动重试机制

### 3. The Fix (修复方案)
- **Alternative Download**: 使用 curl 下载 zip 包作为备选
  ```bash
  curl -L https://github.com/wshobson/agents/archive/refs/heads/main.zip -o agents.zip
  unzip agents.zip
  ```
- **Mirror Sources**: 准备国内镜像（如 ghproxy.com）
  ```bash
  git clone https://ghproxy.com/https://github.com/wshobson/agents.git
  ```
- **Local Cache**: 对于常用仓库，保持本地缓存

### 4. Lessons Learned (教训)
1. **Always Have Fallback**: 网络操作总是有备选方案
2. **Zip vs Git**: 对于只读访问，zip下载比git clone更可靠
3. **Mirror Awareness**: 了解并使用镜像服务

---

## 📌 Issue: 技能目录创建错误 (2026-03-09)

### 1. The Error (错误现场)
- **Problem**: 创建分层目录时，花括号扩展在字符串中不起作用
- **My Code**:
  ```bash
  mkdir -p automation/{web-automation,api-orchestration,data-pipeline}
  ```
- **The Result**: 创建了名为 `{web-automation,api-orchestration,data-pipeline}` 的单个目录，而不是三个目录

### 2. The Root Cause (根本原因)
- **Quote Expansion**: 当花括号扩展在引号内或变量中时，bash不会展开
- **Wrong Context**: 在命令替换或某些shell上下文中，扩展行为不同

### 3. The Fix (修复方案)
- **Explicit Creation**: 明确创建每个目录
  ```bash
  mkdir -p automation/web-automation
  mkdir -p automation/api-orchestration
  mkdir -p automation/data-pipeline
  ```
- **Brace Expansion Check**: 确保花括号扩展在正确的shell上下文中
  ```bash
  # 正确
  mkdir -p automation/{a,b,c}

  # 错误（在变量中）
  dirs="automation/{a,b,c}"
  mkdir -p $dirs  # 不会展开
  ```

### 4. Lessons Learned (教训)
1. **Know Your Shell**: 理解bash扩展规则和上下文
2. **Verify Creation**: 创建目录后验证结果
3. **Explicit over Implicit**: 当不确定时，使用明确的命令

---

## 📌 Issue: SKILL.md 格式不标准 (2026-03-09)

### 1. The Error (错误现场)
- **Problem**: 早期版本的mirofish SKILL.md缺少标准字段
- **Missing Fields**:
  - 没有 `version` 字段
  - 没有 `trigger` 字段
  - 没有 `When to Use This Skill` 章节
  - 没有 `Pre-flight Checks`

### 2. The Root Cause (根本原因)
- **No Standard**: 最初没有遵循wshobson/agents的标准格式
- **Ad-hoc Development**: 边开发边写文档，缺乏规划

### 3. The Fix (修复方案)
- **Standard Template**: 采用标准SKILL.md模板
  ```yaml
  ---
  name: skill-name
  version: 1.0.0
  description: |
    多行描述
  trigger: |
    触发条件
  allowed-tools: [...]
  inputs: [...]
  outputs: [...]
  ---

  ## When to Use This Skill
  ## Pre-flight Checks
  ## Core Process
  ## Best Practices
  ## Common Pitfalls
  ```

### 4. Lessons Learned (教训)
1. **Standard First**: 开发前先确定标准格式
2. **Learn from Best**: 学习优秀技能（如wshobson/agents, cclank/news-aggregator）的格式
3. **Version Control**: 使用版本号管理技能演进

---

## 📌 Issue: 积分不足导致服务中断 (2026-03-09)

### 1. The Error (错误现场)
- **Problem**: 剪映小云雀积分不足，无法生成视频
- **User Message**: "积分不够，寻找其他平台生成视频"

### 2. The Root Cause (根本原因)
- **No Monitoring**: 没有监控积分余额
- **No Alternative**: 没有提前准备替代方案
- **Cost Awareness**: 用户对成本估算不足

### 3. The Fix (修复方案)
- **Pre-flight Cost Check**: 在执行前估算并提示成本
  ```markdown
  ## Pre-flight Checks
  - [ ] 确认剪映积分余额充足（预计消耗 200-400 积分）
  - [ ] 如积分不足，建议使用 Stable Video Diffusion（免费）
  ```
- **Alternative Ready**: 始终准备免费替代方案
  - 剪映小云雀 → Stable Video Diffusion
  - Midjourney → Bing Image Creator
- **Cost Transparency**: 提前告知用户成本

### 4. Lessons Learned (教训)
1. **Cost Transparency**: 始终透明化成本
2. **Free Alternative**: 为每个付费服务准备免费替代
3. **Graceful Degradation**: 服务降级时保持功能可用

---

## 📌 Issue: 嵌套Claude Code会话错误 (2026-03-09)

### 1. The Error (错误现场)
- **Problem**: 尝试在Claude Code会话中启动另一个Claude Code进程
- **My Code**:
  ```bash
  claude /plugin marketplace add wshobson/agents
  ```
- **The Result**: `Error: Claude Code cannot be launched inside another Claude Code session`

### 2. The Root Cause (根本原因)
- **Nested Session**: Claude Code设计禁止嵌套会话
- **Resource Conflict**: 嵌套会话会共享运行时资源并导致崩溃

### 3. The Fix (修复方案)
- **Manual Installation**: 改为手动下载和安装
  ```bash
  curl -L https://github.com/wshobson/agents/archive/refs/heads/main.zip -o agents.zip
  ```
- **Understand Limitations**: 了解工具的设计限制

### 4. Lessons Learned (教训)
1. **Know Tool Limitations**: 了解工具的架构限制
2. **Manual Fallback**: 自动化失败时准备手动方案
3. **Read Error Messages**: 仔细阅读错误信息，通常包含解决方案

---

## 🎯 Prevention Strategies (预防策略)

### For Developers
1. **Always Have Fallback**: 每个自动化步骤都有手动备选
2. **Timeout Management**: 为长时间任务设置合理超时
3. **Network Resilience**: 网络操作有重试和镜像备选
4. **Cost Transparency**: 透明化成本，准备免费替代
5. **Standard Compliance**: 遵循行业标准格式和规范

### For Users
1. **Pre-flight Checks**: 执行前检查所有前提条件
2. **Backup Plans**: 准备Plan B和Plan C
3. **Resource Monitoring**: 监控积分、配额等资源
4. **Error Reading**: 仔细阅读错误信息，不要忽略

---

## 📚 References

- [wshobson/agents MISTAKES.md pattern](https://github.com/wshobson/agents)
- [cclank/news-aggregator-skill MISTAKES.md](https://github.com/cclank/news-aggregator-skill)
- [Anthropic Best Practices](https://docs.anthropic.com/)

---

*Last Updated: 2026-03-09*
*Skill Version: 1.1.0*
