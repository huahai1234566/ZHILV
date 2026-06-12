# 智旅非遗・临沭试点

区块链赋能非遗活态传承的移动端小程序后端服务。

## 功能特性

- 14个完整页面（非遗地图、项目详情、体验预约、文创商城等）
- 区块链分账系统
- AI非遗助手（支持火山引擎/千问API）
- 响应式移动端UI
- API优先架构

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置API密钥

复制 `.env.example` 为 `.env`，并填写API密钥：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```env
# 火山引擎 API 配置
VOLC_API_KEY=your_volc_api_key_here
VOLC_API_SECRET=your_volc_api_secret_here

# 阿里云百炼(千问) API 配置
QWEN_API_KEY=your_qwen_api_key_here

# Flask 配置
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here
```

### 3. 运行服务

```bash
python app.py
```

服务将在 http://0.0.0.0:5000 启动。

## API接口

| 接口 | 方法 | 描述 |
|------|------|------|
| `/` | GET | 首页 |
| `/api/home` | GET | 首页数据 |
| `/api/map` | GET | 非遗地图数据 |
| `/api/project/<id>` | GET | 项目详情 |
| `/api/master/<id>` | GET | 传承人信息 |
| `/api/experience` | GET | 体验预约套餐 |
| `/api/workshop` | GET | 工坊信息 |
| `/api/mall` | GET | 文创商城 |
| `/api/fund` | GET | 传承基金 |
| `/api/ai/chat` | POST | AI对话 |
| `/api/ai/detect` | POST | AI动作检测 |
| `/api/ar/content` | GET | AR内容 |
| `/api/user/profile` | GET | 用户信息 |
| `/api/user/orders` | GET | 订单列表 |
| `/api/datacenter` | GET | 数据中心 |
| `/api/news` | GET | 资讯列表 |
| `/api/order/create` | POST | 创建订单 |

## 部署

### 生产环境

使用gunicorn运行：

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker部署

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

## AI API配置

### 火山引擎
访问 https://console.volcengine.com/ 创建API密钥。

### 阿里云百炼(千问)
访问 https://bailian.console.aliyun.com/ 创建API密钥。

## 项目结构

```
zhilvfeiyi/
├── app.py              # Flask应用主文件
├── config.py            # 配置文件
├── requirements.txt     # Python依赖
├── .env.example         # 环境变量示例
├── templates/
│   └── index.html      # 前端页面(14个页面)
└── static/             # 静态资源目录
```

## 许可证

MIT License
