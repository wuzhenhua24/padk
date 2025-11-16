# My ADK Agent Demo

这是一个基于 Google Agent Development Kit (ADK) 的 Python demo 应用，展示了如何构建一个简单的 AI agent。

## 功能特性

这个 agent 演示了以下核心功能：

- **工具集成**: agent 可以调用自定义的工具函数
  - 获取天气信息（模拟实现）
  - 计算数学表达式
- **对话交互**: 支持多轮对话
- **函数调用**: 展示了 ADK 的函数调用能力

## 项目结构

```
padk/
├── agent.py              # 主要的 agent 实现
├── requirements.txt      # Python 依赖
├── .env.example         # 环境变量示例
└── README.md            # 项目文档（本文件）
```

## 安装步骤

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 API Key

首先，你需要获取 Google AI 的 API key：

1. 访问 [Google AI Studio](https://aistudio.google.com/apikey)
2. 创建一个新的 API key
3. 复制 `.env.example` 为 `.env`：
   ```bash
   cp .env.example .env
   ```
4. 在 `.env` 文件中设置你的 API key：
   ```
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

### 3. 运行 Agent

```bash
python agent.py
```

## 使用示例

启动 agent 后，你可以尝试以下对话：

```
You: What's the weather in San Francisco?
Agent: [调用 get_weather 工具并返回结果]

You: Calculate 25 * 4 + 10
Agent: [调用 calculate 工具并返回计算结果]

You: What is the capital of France?
Agent: [使用模型知识回答问题]
```

## ADK 核心概念

### 1. 客户端初始化

```python
from google import genai
client = genai.Client()
```

### 2. 工具定义

工具是 agent 可以调用的函数。在本示例中，我们定义了两个工具：

- `get_weather`: 获取指定位置的天气信息
- `calculate`: 安全地计算数学表达式

### 3. 聊天会话

```python
chat = client.chats.create(
    model="gemini-2.0-flash-exp",
    config=types.GenerateContentConfig(
        tools=tools,
        temperature=0.7,
    )
)
```

### 4. 函数调用流程

1. 用户发送消息
2. 模型决定是否需要调用工具
3. 如果需要，执行相应的工具函数
4. 将函数结果返回给模型
5. 模型生成最终响应

## 扩展建议

你可以通过以下方式扩展这个 agent：

1. **添加更多工具**：
   - 集成真实的天气 API
   - 添加数据库查询功能
   - 实现文件操作工具

2. **改进对话体验**：
   - 添加对话历史记录
   - 实现上下文管理
   - 支持多模态输入（图片、音频等）

3. **部署选项**：
   - 使用 `adk web` 命令启动 Web UI
   - 集成到现有应用中
   - 部署到 Google Cloud Platform

## 参考资源

- [ADK 官方文档](https://google.github.io/adk-docs/)
- [ADK Python 快速开始](https://google.github.io/adk-docs/get-started/python/)
- [Google AI Studio](https://aistudio.google.com/)
- [ADK GitHub 仓库](https://github.com/google/adk-python)
- [示例项目集合](https://github.com/google/adk-samples)

## 注意事项

- 本示例中的 `get_weather` 函数是模拟实现，实际应用中应该调用真实的天气 API
- `calculate` 函数使用了受限的 `eval()`，仅允许基本的数学运算
- 请妥善保管你的 API key，不要将其提交到版本控制系统中
- `.env` 文件已被添加到 `.gitignore` 中（如果存在的话）

## 许可证

本项目仅供学习和演示使用。
