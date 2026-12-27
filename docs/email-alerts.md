# 信号邮件

平台只会在自动交易扫描识别到入场方向信号时创建邮件提醒。邮件包含币种和方向、信号 K 线时间、发送时间、信号理由以及触发时使用的指标和阈值。信号邮件不是成交回报：受熔断、持仓数、余额或最小下单量限制时，可能有信号但没有成交。

平台关闭或自动扫描未运行时不会产生新邮件任务。配置前的历史信号不会补发；邮件发送失败会按队列策略重试。SMTP 接收成功但本地记录前发生中断时，可能重复发送。详细错误记录在 `logs/platform.log`。

## 配置

在本地创建 `config/email.local.json`，参考 `config/email.example.json`。本地文件不应提交到 Git。

需要填写：

- `enabled`：是否启用提醒
- `host`、`port`：邮件服务商提供的 SMTP 主机和端口
- `security`：`ssl` 或 `starttls`
- `username`、`password`：邮箱账号和 SMTP 授权码
- `recipient`：收件地址

保存后平台会读取配置，无需重启。请勿把 SMTP 密码写进文档、截图或聊天记录。

## 测试

在项目根目录运行以下命令可预览示例信号，无需网络，也不会发送邮件。

```powershell
.\.venv\Scripts\python.exe tools/check_email.py
```

配置完成并启用邮件后，可主动发送一封测试邮件验证 SMTP。此操作不创建交易信号或订单。

```powershell
.\.venv\Scripts\python.exe tools/check_email.py --send
```

若 SMTP 已接受邮件但未收到，请检查垃圾箱和服务商投递记录。若认证失败，核对 SMTP 授权码和加密端口。测试成功仅说明 SMTP 接受了邮件，自动提醒仍依赖平台运行和实际信号。
