# 智扫通机器人智能客服

基于大语言模型（LLM）与 RAG 技术的扫地/扫拖机器人智能客服系统。系统采用 ReAct Agent 架构，具备自主推理与多工具调用能力，支持专业知识问答、天气环境适配判断、个性化使用报告生成等功能。

---

## 功能特性

- **RAG 知识问答**：基于 ChromaDB 向量库，精准检索扫地/扫拖机器人的常见问题、故障排除、维护保养、选购指南等专业知识。
- **ReAct 智能推理**：Agent 遵循「思考 → 行动 → 观察 → 再思考」流程，自主判断信息缺口并调用工具完成复杂任务。
- **环境适配建议**：自动获取用户位置与天气信息，结合知识库判断当前环境是否适合使用扫地机器人。
- **个性化报告生成**：基于用户 ID 与月份，从外部数据获取历史使用记录，自动生成结构化的使用报告与保养建议。
- **流式交互体验**：基于 Streamlit 的 Web 聊天界面，支持流式输出与多轮对话。
- **动态提示词切换**：通过中间件机制，同一套 Agent 无缝适配通用问答与报告生成两种场景。
- **知识库增量更新**：新文档放入 `data` 目录即可自动去重、分片、入库，无需人工干预。

---

## 技术栈

| 层级 | 技术选型 |
|------|----------|
| 大语言模型 | 通义千问 (qwen3-max) |
| 嵌入模型 | DashScope text-embedding-v4 |
| Agent 框架 | LangChain ReAct Agent + LangGraph 中间件 |
| 向量数据库 | ChromaDB |
| 前端界面 | Streamlit |
| 配置管理 | YAML |
| 日志记录 | Python logging |

---

## 项目结构

```
.
├── app.py                      # Streamlit 入口，Web 交互界面
├── agent/
│   ├── react_agent.py          # ReAct Agent 封装
│   └── tools/
│       ├── agent_tools.py      # 7 个核心工具实现
│       └── middleware.py       # 工具监控、日志、动态提示词中间件
├── model/
│   └── factory.py              # 模型工厂（ChatModel / Embeddings）
├── rag/
│   ├── rag_service.py          # RAG 检索增强生成服务
│   └── vector_store.py         # ChromaDB 向量库管理（加载/检索/增量更新）
├── utils/
│   ├── config_handler.py       # YAML 配置加载
│   ├── file_handler.py         # 文件处理（PDF/TXT 加载、MD5 计算）
│   ├── logger_handler.py       # 日志管理
│   ├── path_tool.py            # 路径工具
│   └── prompt_loader.py        # 提示词文件加载
├── config/
│   ├── agent.yml               # Agent 配置（外部数据路径）
│   ├── chroma.yml              # ChromaDB 配置（分片、路径、检索参数）
│   ├── prompts.yml             # 提示词文件路径配置
│   └── rag.yml                 # RAG 配置（模型名称）
├── prompts/
│   ├── main_prompt.txt         # 主系统提示词（通用客服场景）
│   ├── rag_summarize.txt       # RAG 总结提示词模板
│   └── report_prompt.txt       # 报告生成专用提示词
├── data/                       # 知识库文档目录
│   ├── 扫地机器人100问.pdf
│   ├── 扫地机器人100问2.txt
│   ├── 扫拖一体机器人100问.txt
│   ├── 故障排除.txt
│   ├── 维护保养.txt
│   ├── 选购指南.txt
│   └── external/
│       └── records.csv         # 外部用户数据示例
├── PROJECT_STAR.md             # 项目 STAR 法则描述
├── requirements.txt            # Python 依赖
└── .gitignore                  # Git 忽略规则
```

---

## 快速开始

### 1. 克隆项目

```bash
git clone <你的仓库地址>
cd agent
```

### 2. 创建虚拟环境

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置环境变量

项目使用阿里灵积 DashScope 提供的模型服务，需要设置 API Key：

```bash
# Windows PowerShell
$env:DASHSCOPE_API_KEY="your-dashscope-api-key"

# Windows CMD
set DASHSCOPE_API_KEY=your-dashscope-api-key

# macOS/Linux
export DASHSCOPE_API_KEY=your-dashscope-api-key
```

> 也可在项目根目录创建 `.env` 文件（需自行加载），或直接在代码中配置。

### 5. 启动应用

```bash
streamlit run app.py
```

浏览器将自动打开 `http://localhost:8501`。

---

## 配置说明

### 模型配置 (`config/rag.yml`)

```yaml
chat_model_name: qwen3-max          # 聊天模型名称
embedding_model_name: text-embedding-v4  # 嵌入模型名称
```

### 向量库配置 (`config/chroma.yml`)

```yaml
collection_name: agent              # ChromaDB 集合名
persist_directory: chroma_db        # 持久化目录
k: 3                                # 检索返回的文档数量
data_path: data                     # 知识文档存放路径
chunk_size: 200                     # 文本分片大小
chunk_overlap: 20                   # 分片重叠长度
separators: ["\n\n", "\n", ".", "!", "?", "。", "！", "？", " ", ""]
```

### 外部数据配置 (`config/agent.yml`)

```yaml
external_data_path: data/external/records.csv
```

---

## 知识库管理

将知识文档（支持 `.txt` 和 `.pdf` 格式）放入 `data/` 目录，系统会在运行时自动完成以下流程：

1. 计算文件 MD5，与 `md5.text` 中的记录比对，跳过已入库文件；
2. 读取文件内容，使用 `RecursiveCharacterTextSplitter` 进行智能分片；
3. 通过 `DashScopeEmbeddings` 向量化后存入 ChromaDB；
4. 将新文件的 MD5 写入 `md5.text`，避免下次重复加载。

**注意**：`chroma_db/` 和 `md5.text` 为运行时自动生成文件，已加入 `.gitignore`，无需手动提交。

---

## 核心工具说明

| 工具名 | 功能 | 场景 |
|--------|------|------|
| `rag_summarize` | 从向量库检索专业知识 | 回答产品使用、故障、保养等问题 |
| `get_weather` | 获取指定城市天气 | 判断环境是否适合使用机器人 |
| `get_user_location` | 获取用户所在城市 | 配套天气查询或地域化建议 |
| `get_user_id` | 获取当前用户 ID | 个性化报告的前置信息 |
| `get_current_month` | 获取当前月份 | 报告生成时确定时间范围 |
| `fetch_external_data` | 获取用户历史使用记录 | 报告生成的数据来源 |
| `fill_context_for_report` | 注入报告场景上下文 | 触发提示词切换至报告模式 |

---

## 报告生成流程

当用户意图为「生成/查询个人使用报告」时，Agent 将严格遵循以下链路：

```
获取用户 ID → 获取报告月份 → fill_context_for_report → fetch_external_data → 生成报告
```

`fill_context_for_report` 调用后，中间件会自动将上下文标记为报告场景，后续模型将切换至报告生成专用提示词，输出结构化的 Markdown 格式报告。

---

## 中间件机制

- **`monitor_tool`**：记录工具调用的名称、入参和执行结果，失败时自动抛出异常并记录错误日志。
- **`log_before_model`**：每次调用 LLM 前记录消息数量及内容，便于追踪 Agent 推理轨迹。
- **`report_prompt_switch`**：根据运行时上下文中的 `report` 标记，在通用客服提示词与报告生成提示词之间动态切换。

---

## 许可证

[MIT](LICENSE)
