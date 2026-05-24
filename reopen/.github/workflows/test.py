import smtplib
from email.mime.text import MIMEText
from email.header import Header

# ===== 邮箱配置 =====
SMTP_SERVER = "smtp.163.com"
SMTP_PORT = 465
SENDER_EMAIL = "15800598839@163.com"
SENDER_PASSWORD = "AJxCAcKjAW3GYUES" 
RECEIVER_EMAIL = "1550430042@qq.com"
# ===================

# 创建一个简单的测试邮件
subject = "持仓简报系统 - 邮件功能测试"
body = """
这是一封测试邮件。

如果你收到了这封邮件，说明你的邮箱配置和邮件发送功能都已正确调通。

接下来，你可以修复RSS抓取的问题了。

祝好，
你的持仓简报机器人
"""

msg = MIMEText(body, "plain", "utf-8")
msg["Subject"] = Header(subject, "utf-8")
msg["From"] = SENDER_EMAIL
msg["To"] = RECEIVER_EMAIL

try:
    # 使用 SSL 连接 163 邮箱
    server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, timeout=30)
    # 登录邮箱
    server.login(SENDER_EMAIL, SENDER_PASSWORD)
    # 发送邮件
    server.sendmail(SENDER_EMAIL, [RECEIVER_EMAIL], msg.as_string())
    # 断开连接
    server.quit()
    print("✅ 测试邮件发送成功！")
except Exception as e:
    print(f"❌ 测试邮件发送失败: {e}")