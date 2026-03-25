# Interview-to-PRD Agent（访谈转 PRD 智能体）

> 将**单份用户访谈逐字稿**转化为**结构化、有证据支撑的功能 PRD**：三步 Agent 流水线 + **人在回路**中选择最终功能方案。

当前包含：
- **命令行（CLI）**：适合工程向演示与脚本化运行
- **轻量 Flask 网页**：适合非技术向产品经理演示

## 为什么要做这个项目

产品经理往往要花大量时间从访谈稿里抽洞察、再写成可执行的 PRD。本工具把 **洞察 → 功能候选 → PRD** 串成流水线，同时在**选哪一个功能**这一步把决定权交给 PM。

**它试图解决的问题：**
- 读完 30 分钟访谈稿再写 PRD，动辄 **2～4 小时**
- 洞察容易丢、或被改写成没有原文依据的表述
- PRD 常常**无法追溯到真实用户原话**

## 工作流程

```
┌─────────────────┐
│  访谈逐字稿      │   产品
│  Transcript     │   上下文 (JSON)
└────────┬────────┘       │
         │                │
         ▼                ▼
┌─────────────────────────────┐
│  步骤 1：洞察抽取            │  → 痛点、目标、未满足需求
│  (LLM + 结构化输出)          │     附逐字引用
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│  步骤 2：功能推荐            │  → 3 个候选：保守 /
│  (LLM + 结构化输出)          │     平衡 / 进取
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│  🧑 人在回路                │  PM 从 3 个里选 1 个
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│  步骤 3：PRD 生成            │  → 结构化 PRD：证据、
│  (LLM + 结构化输出)          │     指标、范围
└─────────────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│  输出：Markdown + JSON      │
└─────────────────────────────┘
```

## 关键设计取舍

| 决策点 | 选择 | 原因 |
|---|---|---|
| LLM 接入 | OpenAI SDK（兼容 DashScope / 通义千问） | 生态成熟、文档清晰、支持 JSON 模式 |
| 输出形态 | Pydantic → JSON → Markdown | 结构化便于评测；Markdown 便于人读 |
| 功能选择 | 人从 3 选 1 | PM 掌控关键决策，避免「被 Agent 代劳」 |
| Prompt 设计 | 角色 + 规则 + Schema | 显式约束降低胡编，强化有据可依 |

## 快速开始

### 环境要求

- Python 3.11+
- OpenAI API Key（或 DashScope / 通义千问 Key）

### 安装

```bash
git clone https://github.com/Nianwu025/interview-to-prd-agent.git
cd interview-to-prd-agent

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env
# 编辑 .env，填入你的 API Key
```

### 启动网页应用

```bash
python app.py
```

浏览器打开 `http://localhost:8000`。

网页提供：
- 产品落地页：说明工具如何工作
- 交互工作台：逐字稿 → 洞察 → 选功能 → PRD
- Markdown 预览与下载

### 用示例数据跑 CLI

```bash
python main.py
```

会使用内置样例访谈（大学生二手交易痛点相关）。

### 使用自己的数据

```bash
python main.py \
  --transcript path/to/your/transcript.txt \
  --context path/to/your/context.json
```

**context.json 格式示例：**
```json
{
  "product_name": "你的产品名",
  "product_context": "简要描述",
  "target_user": "目标用户画像",
  "business_goal": "当前业务目标",
  "focus_area": "可选：关注领域",
  "constraints": "团队/时间/技术等约束",
  "language": "zh-CN"
}
```

## 项目结构

```
interview-to-prd-agent/
├── app.py                          # Flask 网页入口
├── main.py                         # CLI 入口与编排
├── templates/
│   ├── index.html                  # 落地页
│   └── demo.html                   # 交互工作台
├── static/
│   ├── app.js                      # 前端交互
│   └── site.css                    # 样式
├── src/
│   ├── agent/
│   │   ├── insight_extractor.py    # 步骤 1：逐字稿 → 洞察
│   │   ├── feature_recommender.py  # 步骤 2：洞察 → 3 个功能
│   │   └── prd_generator.py        # 步骤 3：功能 → PRD
│   ├── models/
│   │   ├── input_schema.py         # 输入数据契约
│   │   ├── insight_schema.py       # InterviewInsights 模型
│   │   ├── feature_schema.py       # FeatureRecommendations 模型
│   │   └── prd_schema.py           # PRDDocument 模型
│   ├── prompts/
│   │   ├── insight_prompt.py       # 洞察抽取 Prompt
│   │   ├── feature_prompt.py       # 功能推荐 Prompt
│   │   └── prd_prompt.py           # PRD 生成 Prompt
│   └── utils/
│       ├── llm_client.py           # LLM 封装（OpenAI / DashScope）
│       └── renderer.py             # JSON → Markdown 渲染
├── examples/
│   ├── sample_transcript.txt       # 示例访谈逐字稿
│   └── sample_context.json         # 示例产品上下文
├── eval/
│   └── rubric.md                   # 评测量表（9 条标准）
├── output/                         # 运行生成物（默认不入库）
├── requirements.txt
├── Procfile                        # Render / Heroku 风格 Web 进程
├── runtime.txt                     # 给 Render 的 Python 版本提示
├── render.yaml                     # Render Blueprint（可选一键部署）
├── .env.example
└── LICENSE
```

## Prompt 工程要点

每一步 Agent 的 Prompt 都包含：

1. **角色设定** — 建立用户研究 / PM 等专业语境  
2. **显式规则** — 降低典型失败模式，例如：  
   - 「引用必须逐字，不得改写」  
   - 「需求必须可验证，不得空泛」  
   - 「三个功能方案必须在策略上有明显差异」  
3. **Schema 注入** — 附上 Pydantic 模型结构，约束结构化输出  
4. **语言对齐** — 输出语言跟随逐字稿 / 配置语言  

## 评测

采用 **Minimal Verifiable Evaluation（MVE）** 思路：

- **6 段测试逐字稿**：覆盖清晰、嘈杂、极简、矛盾、跨领域等信号  
- **每段跑 3 次**：观察稳定性  
- **9 项打分**：分洞察 / 功能 / PRD 三层  
- **通过线**：平均分 ≥ 30/45（约 67%）  

完整量表见 [`eval/rubric.md`](eval/rubric.md)。

## 使用 DashScope（通义千问）

编辑 `.env`：

```env
OPENAI_API_KEY=sk-your-dashscope-key
LLM_PROVIDER=dashscope
LLM_MODEL=qwen-plus
```

底层使用 OpenAI 官方 SDK + 自定义 Base URL，因此凡 **OpenAI 兼容接口** 均可接入。

## 部署到 Render

仓库已包含 **`Procfile`**、**`runtime.txt`**、**`render.yaml`**，生产环境用 **Gunicorn** 启动 Flask（不用开发服务器）。

### 方式 A：Blueprint（推荐）

1. 打开 [Render 控制台](https://dashboard.render.com)，选 **New → Blueprint**。  
2. 连接本 GitHub 仓库并选择要部署的分支。  
3. Render 会读取 **`render.yaml`**。按提示设置 **`OPENAI_API_KEY`**（若用通义，再改 **`LLM_MODEL`** / **`LLM_PROVIDER`**）。  
4. 部署完成后访问服务 URL；**`/health`** 应返回 `{"status":"ok"}`。

### 方式 B：Web Service（手动）

1. **New → Web Service**，连接仓库。  
2. **Runtime：** Python  
3. **Build command：** `pip install -r requirements.txt`  
4. **Start command：** `gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 8 --timeout 120`  
   （若 Render 识别 **`Procfile`**，此项可留空。）  
5. **Environment：** 至少配置 `OPENAI_API_KEY`；可选 `LLM_PROVIDER`、`LLM_MODEL`、`DASHSCOPE_BASE_URL`（见 `.env.example`）。

**说明：** 免费实例闲置后会休眠，唤醒后首个请求可能较慢。LLM 调用可能长达数十秒，**`--timeout 120`** 可减少长请求被 Worker 强杀的概率。

## 路线图

- [ ] 批处理：多篇逐字稿合并洞察  
- [ ] 多访谈综合：跨访谈模式识别  
- [ ] 导出到 Notion / 飞书文档  
- [ ] 登录与历史运行记录  

## 许可证

MIT — 见 [LICENSE](LICENSE)。
