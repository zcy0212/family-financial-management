<!-- superpowers-zh:begin (do not edit between these markers) -->
# Superpowers-ZH 中文增强版

本项目已安装 superpowers-zh 技能框架（20 个 skills）。

## 核心规则

1. **收到任务时，先检查是否有匹配的 skill** — 哪怕只有 1% 的可能性也要检查
2. **设计先于编码** — 收到功能需求时，先用 brainstorming skill 做需求分析
3. **测试先于实现** — 写代码前先写测试（TDD）
4. **验证先于完成** — 声称完成前必须运行验证命令

## 可用 Skills

Skills 位于 `.claude/skills/` 目录，每个 skill 有独立的 `SKILL.md` 文件。

- **brainstorming**: 在任何创造性工作之前必须使用此技能——创建功能、构建组件、添加功能或修改行为。在实现之前先探索用户意图、需求和设计。
- **dispatching-parallel-agents**: 当面对 2 个以上可以独立进行、无共享状态或顺序依赖的任务时使用
- **executing-plans**: 当你有一份书面实现计划需要在单独的会话中执行，并设有审查检查点时使用
- **finishing-a-development-branch**: 当实现完成、所有测试通过、需要决定如何集成工作时使用
- **receiving-code-review**: 收到代码审查反馈后、实施建议之前使用
- **requesting-code-review**: 完成任务、实现重要功能或合并前使用
- **subagent-driven-development**: 当在当前会话中执行包含独立任务的实现计划时使用
- **systematic-debugging**: 遇到任何 bug、测试失败或异常行为时使用
- **test-driven-development**: 在实现任何功能或修复 bug 时使用，在编写实现代码之前
- **using-git-worktrees**: 当需要开始与当前工作区隔离的功能开发时使用
- **using-superpowers**: 在开始任何对话时使用
- **verification-before-completion**: 在宣称工作完成、已修复或测试通过之前使用
- **writing-plans**: 当你有规格说明或需求用于多步骤任务时使用
- **writing-skills**: 当创建新技能、编辑现有技能或在部署前验证技能是否有效时使用

## 如何使用

当任务匹配某个 skill 时，使用 `Skill` 工具加载对应 skill 并严格遵循其流程。绝不要用 Read 工具读取 SKILL.md 文件。

如果你认为哪怕只有 1% 的可能性某个 skill 适用于你正在做的事情，你必须调用该 skill 检查。
<!-- superpowers-zh:end -->

---

# 家庭财务罗盘 (Family Finance Compass)

夫妻/家庭成员共同管理财务的轻量化应用。微信小程序（前端）+ Python Flask（后端）+ MySQL 8.0，前后端分离架构。

核心场景：一个用户创建家庭（获得邀请码），另一方输入邀请码加入，之后两人共享所有财务数据。

---

## 技术栈

| 层 | 技术 |
|---|------|
| 后端 | Python 3.9+ / Flask 3.x / SQLAlchemy / PyJWT |
| 数据库 | MySQL 8.0 / PyMySQL |
| 前端 | 微信小程序 (WeChat Mini Program) / Vant Weapp |
| 部署 | Flask dev server (开发) / Gunicorn + Nginx (生产规划) |

## 目录结构

```
family-financial-management/
├── plan/
│   └── IMPLEMENTATION_PLAN.md          # 架构设计与实施计划（权威参考）
│
├── backend/
│   ├── wsgi.py                         # 应用入口
│   ├── requirements.txt
│   ├── seed_categories.py              # 系统默认标签种子数据
│   ├── init_db.py                      # 数据库初始化（建表+种子+示例数据）
│   ├── .env.example                    # 环境变量模板
│   │
│   ├── app/
│   │   ├── __init__.py                 # create_app() 工厂函数
│   │   ├── config.py                   # Dev/Prod 配置
│   │   ├── extensions.py               # db, cors 扩展初始化
│   │   │
│   │   ├── models/                     # 数据模型层
│   │   │   ├── base.py                 # BaseMixin（id, created_at, to_dict）
│   │   │   ├── user.py                 # 用户（open_id, family_id FK）
│   │   │   ├── family.py               # 家庭（name, invite_code UNIQUE）
│   │   │   ├── category.py             # 标签（family_id维度，UNIQUE约束）
│   │   │   ├── transaction.py          # 流水（family_id隔离，created_by审计）
│   │   │   └── asset.py                # 资产（family_id隔离，created_by审计）
│   │   │
│   │   ├── api/                        # API 蓝图层
│   │   │   ├── __init__.py             # register_blueprints()
│   │   │   ├── auth.py                 # POST /api/auth/login
│   │   │   ├── family.py               # /api/family CRUD
│   │   │   ├── category.py             # /api/categories（占位）
│   │   │   ├── transaction.py          # /api/transactions（占位）
│   │   │   ├── asset.py                # /api/assets（占位）
│   │   │   └── dashboard.py            # /api/dashboard（占位）
│   │   │
│   │   ├── middleware/
│   │   │   └── auth.py                 # @login_required + @family_required
│   │   │
│   │   ├── services/                   # 业务逻辑层
│   │   │   ├── auth_service.py          # 微信 code → JWT（已实现）
│   │   │   ├── family_service.py        # 家庭 CRUD（已实现）
│   │   │   ├── category_service.py      # 标签服务（占位）
│   │   │   ├── transaction_service.py   # 流水服务（占位）
│   │   │   └── asset_service.py         # 资产服务（占位）
│   │   │
│   │   └── utils/
│   │       ├── errors.py               # 错误码定义（40001-50002）
│   │       ├── response.py             # json_ok() / json_error()
│   │       ├── seed_data.py            # 共享种子数据常量
│   │       └── wechat.py               # 微信 code2session
│
├── miniapp/                            # 微信小程序（待创建）
└── .claude/                            # Claude Code 配置
    └── skills/                         # superpowers-zh 技能
```

## 数据库

### E-R 关系

```
families (1) ──< (N) users            (每个用户属于一个家庭)
families (1) ──< (N) transactions     (流水按家庭隔离)
families (1) ──< (N) assets           (资产按家庭隔离)
families (1) ──< (N) categories       (自定义标签按家庭共享)
users    (1) ──< (N) transactions     (created_by 记录操作人)
users    (1) ──< (N) assets           (created_by 记录操作人)
(categories) ──< (N) transactions
(categories) ──< (N) assets
```

### 5 张核心表

| 表 | 主键 | 隔离键 | 审计键 | 关键约束 |
|---|------|--------|--------|---------|
| `families` | id | — | created_by FK→users | invite_code UNIQUE |
| `users` | id | family_id FK→families (NULL=未加入) | — | open_id UNIQUE |
| `categories` | id | family_id (0=系统, >0=家庭) | — | UNIQUE(family_id, type, name) |
| `transactions` | id | family_id FK | created_by FK | 三条复合索引 |
| `assets` | id | family_id FK | created_by FK | 单列索引 |

### 核心设计决策

- **数据隔离维度**：所有业务表以 `family_id` 隔离（替代传统的 `user_id`），`created_by` 仅用于展示记账人
- **金额存储**：DECIMAL(12,2)，JSON 传输以字符串形式传递，避免浮点精度问题
- **一人一家庭**：用户只能属于一个家庭，加入新家庭前需退出
- **标签共享模型**：`family_id=0` 为系统全局默认标签，`family_id>0` 为家庭自定义标签
- **邀请码机制**：6 位随机字符串（排除 0/O/1/I），冲突时重试 + 数据库 UNIQUE 约束兜底
- **游标分页**：流水查询使用 base64(`created_at|id`) 游标

## 鉴权体系（两层中间件）

### 第一层：`@login_required`
- 从 `Authorization: Bearer <token>` 提取 JWT
- 验证后注入 `g.current_user_id` 和 `g.current_open_id`
- JWT Payload：`{ sub: user_id, open_id, iat, exp }`，HS256，72h

### 第二层：`@family_required`
- 检查 `family_id` 是否为 NULL，注入 `g.current_family_id`
- 所有业务接口需此层，未加入家庭返回 `ERR_FAMILY_REQUIRED (40301)`

## API 接口

### 已实现
| 方法 | 路径 | 鉴权 | 说明 |
|------|------|:---:|------|
| POST | `/api/auth/login` | 否 | 微信登录 |
| POST | `/api/family/create` | login | 创建家庭 |
| POST | `/api/family/join` | login | 加入家庭 |
| GET | `/api/family/info` | login | 家庭信息+成员 |
| POST | `/api/family/leave` | login | 退出家庭 |

### 占位（待实现）
| 方法 | 路径 | 鉴权 |
|------|------|:---:|
| GET/POST | `/api/categories` | login+family |
| GET/POST | `/api/transactions` | login+family |
| GET/PUT/DELETE | `/api/transactions/:id` | login+family |
| GET/POST | `/api/assets` | login+family |
| GET | `/api/assets/summary` | login+family |
| PUT/DELETE | `/api/assets/:id` | login+family |
| GET | `/api/dashboard/monthly-summary` | login+family |

### 统一响应格式
```json
// 成功: { "code": 0, "message": "ok", "data": {...} }
// 错误: { "code": 40001, "message": "...", "detail": null }
```

错误码区间：400xx(客户端) / 401xx(认证) / 403xx(授权) / 404xx(资源) / 409xx(冲突) / 500xx(服务器)

## 快速启动

```bash
cd backend
cp .env.example .env     # 修改数据库连接
pip install --only-binary :all: -r requirements.txt
mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS family_finance CHARSET utf8mb4;"
python init_db.py        # 建表+种子数据+示例数据
python wsgi.py           # http://127.0.0.1:5000
```

## 开发约定

- **中文注释 + 英文标识符**
- **Blueprint 模式**：每模块一个蓝图，`app/api/__init__.py` 统一注册
- **Service 层**：业务逻辑放 services/，API route 仅做参数校验和响应
- **数据隔离铁律**：所有业务查询必带 `family_id = g.current_family_id`
- **错误返回**：始终用 `json_error(ERR_CODE)`，不裸抛异常

## 实施进度

| 阶段 | 内容 | 状态 |
|------|------|:---:|
| 1. 后端基础 | Flask 骨架、5表模型、两层鉴权、种子数据 | ✅ |
| 2. 登录+家庭API | 微信登录、家庭 CRUD | ✅ |
| 3. 标签 API | 标签查询/创建（family_id 维度） | ⬜ |
| 4. 流水 API | 流水 CRUD（含游标分页+月度看板） | ⬜ |
| 5. 资产 API | 资产 CRUD + 汇总 | ⬜ |
| 6-9. 前端 | 小程序页面 UI | ⬜ |
| 10. 打磨 | 空状态、错误处理、加载骨架屏 | ⬜ |
