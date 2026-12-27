"""Preview or explicitly send a signal email test."""
import argparse
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "platform" / "backend"))
import notifications


def main():
    parser = argparse.ArgumentParser(description="预览邮件或发送 SMTP 测试邮件")
    parser.add_argument("--send", action="store_true", help="实际发送一封测试邮件")
    args = parser.parse_args()
    row = dict(inst="BTC-USDT-SWAP", side="long", bar_ts=int(time.time() * 1000),
               reason="15m bullish + 5m golden cross", detail="{}")
    if not args.send:
        print("本地示例信号", row["inst"], "做多")
        print(notifications._explanation(row["reason"], row["side"], {}))
        print("预览完成。使用 --send 才会连接 SMTP 并发送测试邮件。")
        return 0
    try:
        cfg = notifications.settings()
        if cfg is None:
            print("请先填写 config/email.local.json 并启用 enabled。")
            return 1
        notifications.send(cfg, row, test=True)
        print("SMTP 已接受测试邮件，请检查收件箱和垃圾箱。")
        return 0
    except Exception as exc:
        print("邮件测试失败，错误类型", type(exc).__name__)
        return 1


if __name__ == "__main__":
    sys.exit(main())
