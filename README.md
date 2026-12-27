# OKX EMA Trader

面向 OKX USDT 永续合约的本地交易工作台与策略研究项目。使用 Vue 3、FastAPI 和 SQLite 提供行情观察、模拟交易、策略回放与独立实盘执行入口。

## 功能

- **行情工作台**：查看 K 线、价格、收藏标的、热门合约及按日期排序的涨跌榜。
- **本地模拟交易**：手动开平仓、自动扫描信号、查看持仓和权益变化。
- **策略与回测**：使用 5 分钟和 15 分钟均线、ADX 与价格偏离过滤生成信号，支持交叉、趋势及回调等策略规则。
- **风险管理**：按权益和止损距离计算仓位，限制组合及同方向风险，提供固定止损、回撤和连续亏损熔断。
- **交易复盘**：筛选历史订单，查看盈亏、退出原因和信号信息，导出 CSV。
- **信号邮件**：通过本地 SMTP 配置发送包含时间、方向和触发理由的提醒。
- **实盘执行**：独立校验 OKX 账户、持仓、委托与保护单，支持暂停新增仓位及重启对账。

## 启动

Windows 下双击 `start-platform.bat`，浏览器访问 http://127.0.0.1:8788。保持启动窗口运行，使用 Ctrl+C 停止服务。首次构建前端需要 Node.js 和 npm。

手动准备 Python 环境时可执行

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
set PYTHONPATH=src
```

命令行回测和模拟执行器可分别运行

```bat
python -m okx_ema_trader.backtest --days 90
python -m okx_ema_trader.executor --dry-run
python -m okx_ema_trader.executor
```

## 交易环境

| 环境 | 说明 |
| --- | --- |
| 网页模拟 | 使用本地数据库记录订单和余额 |
| 命令行执行器 | 使用 OKX 模拟盘凭证提交模拟订单 |
| 网页实盘 | 使用独立实盘凭证提交真实订单 |

三个环境的账本彼此独立。实盘需要在本机 OKX 配置中提供有效凭证，默认选择 `live` 档，可用 `OKX_LIVE_PROFILE` 指定其他档。切换实盘会启动自动交易，请先阅读[实盘说明](docs/live-trading.md)。

## 目录与配置

| 路径 | 用途 |
| --- | --- |
| `platform/backend/` | API、行情、模拟账户、自动交易和实盘执行 |
| `platform/frontend/` | Vue 工作台和图表组件 |
| `src/okx_ema_trader/` | 策略、指标、回测、交易执行及风控 |
| `config/config.yaml` | 模拟和命令行基础配置 |
| `config/pilot.yaml` | 网页实盘候选配置 |
| `data/` | 本地数据库与独立实盘账本 |
| `logs/` | 运行日志 |
| `tests/` | 离线回归测试 |

## 使用文档

- [平台使用说明](docs/usage.md)
- [实盘切换与对账](docs/live-trading.md)
- [实盘风险参数](docs/pilot-risk-controls.md)
- [热门币种与涨跌榜](docs/market-rankings.md)
- [历史订单](docs/order-history.md)
- [邮件配置](docs/email-alerts.md)
- [界面规范](docs/ui-design-system.md)
- [持仓强平复盘与策略审阅稿](docs/position-risk-review.md)

## 风险与数据

策略回测和模拟收益不能保证实盘盈利。止损可能受跳空、滑点、网络和交易所状态影响，实际损失可能超过预算。请勿提交 API 密钥、邮件授权码或账户数据。实盘出现对账异常时应先核对 OKX 持仓和委托，避免清空账本。
