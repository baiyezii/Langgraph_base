LangGraph 课程项目
本仓库包含 FreeCodeCamp LangGraph 课程的全部代码，以及所有练习题的完整解决方案。通过 Python 脚本和交互式 Jupyter Notebook，带你从基础到进阶，掌握使用 LangGraph 构建智能体应用的方法。

---
目录
- [项目简介](#项目简介)
- [仓库结构](#仓库结构)
- [快速上手（Docker 环境）](#快速上手docker-环境)
  - [1. 克隆项目](#1-克隆项目)
  - [2. 启动 Docker 容器](#2-启动-docker-容器)
  - [3. 安装项目依赖](#3-安装项目依赖)
  - [4. 配置环境变量](#4-配置环境变量)
  - [5. 运行 JupyterLab](#5-运行-jupyterlab)
- [使用指南](#使用指南)
- [项目练习](#项目练习)
- [依赖说明](#依赖说明)

---
项目简介
LangGraph 是一个 Python 框架，它允许你使用图结构来设计和管理应用中的任务流。本课程通过循序渐进的练习、智能体实现和交互式 Notebook，帮助你从基础概念到实战应用，全面掌握 LangGraph。


---
```
仓库结构  
LangGraph-Course/   
├── README.md                # 项目说明文档  
├── docker-compose.yml       # Docker 容器启动配置  
├── Dockerfile               # 深度学习环境构建文件  
├── requirements.txt         # 全局项目依赖  
├── test_torch.py            # 容器 GPU 环境检测脚本  
├── .gitignore               # Git 上传忽略配置  
└── src/                    # 核心项目代码文件夹  
    ├── Agents/              # 各类 AI 智能体实战代码  
    ├── Exercises/           # 课程课后练习答案  
    └── Graphs/              # LangGraph 基础语法示例
```
核心目录说明：
- Agents/：实现了多种智能体，包括检索增强生成（RAG）、文档生成等实战场景。
- Exercises/：对应课程每一节的练习题 Notebook（如 Exercise_Graph1.ipynb）。
- Graphs/：从 “Hello World” 到循环控制，逐步演示 LangGraph 的核心模式。

---
快速上手（Docker 环境）
推荐使用你已配置好的 deep_learning Docker 容器，避免本地环境冲突，直接享受 GPU 加速。
1. 克隆项目
在你的宿主机终端执行：
git clone https://github.com/你的用户名/LangGraph-Course.git
cd LangGraph-Course
2. 进入 Docker 容器
docker exec -it deep_learning bash
cd /workspace/LangGraph-Course
3. 安装项目依赖
pip install -r requirements.txt
4. 配置环境变量
如果需要使用 OpenAI 等 API，请在项目根目录创建 .env 文件：
echo "OPENAI_API_KEY=你的API密钥" > .env
# 可根据需要添加其他变量，如 LANGCHAIN_API_KEY
5. 运行 JupyterLab
pip install jupyterlab  # 如未安装
jupyter lab --ip 0.0.0.0 --port 8888 --allow-root
启动后，通过浏览器访问 http://localhost:8888 即可打开。

---
使用指南
- 打开并运行 Graphs/ 和 Exercises/ 目录下的 Notebook，进行交互式学习和练习。
- 运行 Agents/ 目录下的 Python 脚本，体验更复杂的智能体应用。
- 所有代码都已适配你配置的 Docker 环境，直接在容器内运行即可。

---
项目练习
Exercises/ 目录下包含了课程中所有练习题的完整解决方案：
- Exercise_Graph1.ipynb：智能体状态管理与基础图结构使用。
- Exercise_Graph2.ipynb：用户输入处理与图可视化。
- Exercise_Graph3.ipynb：个性化设置与技能化响应实现。
- Exercise_Graph4.ipynb / Exercise_Graph5.ipynb：高级图操作与多智能体协作。

---
依赖说明
核心依赖库（完整列表见 requirements.txt）：
- langgraph
- langchain
- ipython
- langchain_openai
- langchain_community
- python-dotenv
- typing
- chromadb
- langchain_chroma
一键安装所有依赖：
pip install -r requirements.txt