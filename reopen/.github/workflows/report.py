import requests
import smtplib
import re
from email.mime.text import MIMEText
from email.header import Header
import xml.etree.ElementTree as ET
import os
from datetime import datetime, timedelta

# ========== 邮箱配置（从 GitHub Secrets 读取）==========
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT", 465))
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")

# ========== 你的持仓 ==========
PORTFOLIO = {
    "中证500": 11000,
    "电力ETF": 8000,
    "港股ETF": 5000,
    "纳斯达克ETF": 6000,
    "现金": 2000,
    "债券": 50000
}

# ========== RSS 源 ==========
RSS_FEEDS = [
    "https://rsshub.app/wallstreetcn/global",   # 华尔街见闻全球市场
    "https://rsshub.app/cls/telegraph"          # 财联社电报
]


def clean_html(text):
    """去掉 HTML 标签，只留纯文本"""
    if not text:
        return ""
    clean = re.sub(r'<[^>]+>', '', text)
    clean = re.sub(r'\s+', ' ', clean).strip()
    return clean


def fetch_rss(url, timeout=15):
    """抓取单个 RSS 源，返回文章列表"""
    try:
        resp = requests.get(url, timeout=timeout, headers={"User-Agent": "Mozilla/5.0"})
        resp.raise_for_status()
        root = ET.fromstring(resp.content)
        articles = []
        for item in root.findall(".//item"):
            title = item.findtext("title", "") or ""
            desc = item.findtext("description", "") or ""
            pub_date = item.findtext("pubDate", "") or item.findtext("lastBuildDate", "") or ""
            articles.append({
                "title": clean_html(title),
                "description": clean_html(desc),
                "pub_date": pub_date
            })
        return articles
    except Exception as e:
        print(f"RSS 抓取失败 ({url}): {e}")
        return []


def get_news():
    """合并多个 RSS 源，去重，只保留近 24 小时的新闻"""
    all_articles = []
    for url in RSS_FEEDS:
        all_articles.extend(fetch_rss(url))

    # 简单去重（按标题）
    seen = set()
    unique = []
    for art in all_articles:
        if art["title"] not in seen:
            seen.add(art["title"])
            unique.append(art)

    # 这里只做数量截断，不做时间过滤（RSS 通常已经是最近条目）
    return unique[:20]


def classify(articles):
    """按关键词把新闻分配到你的持仓板块"""
    report = {
        "中证500": [],
        "电力": [],
        "港股": [],
        "纳斯达克": []
    }

    sector_map = {
        "中证500": ["中证500", "中小盘", "中盘", "中证 500", "ZZ500"],
        "电力": ["电力", "电网", "绿电", "公用事业", "发电", "能源"],
        "港股": ["港股", "恒生", "港股通", "H股", "恒指"],
        "纳斯达克": ["纳斯达克", "美联储", "科技股", "美股", "纳指"]
    }

    for art in articles:
        title = art["title"]
        desc = art["description"]
        content = title + desc

        for sector, kws in sector_map.items():
            if any(k.lower() in content.lower() for k in kws):
                # 简单情绪表情
                if any(w in content for w in ["涨", "利好", "突破", "飙升", "新高"]):
                    emoji = "🟢"
                elif any(w in content for w in ["跌", "暴跌", "利空", "风险", "紧张"]):
                    emoji = "🔴"
                else:
                    emoji = "⚪"
                report[sector].append(f"{emoji} {title}")
                break  # 一条新闻只归入一个板块

    return report


def send_email(subject, body):
    """通过 SMTP 发送邮件"""
    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = Header(subject, "utf-8")
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL

    try:
        if SMTP_PORT == 465:
            server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
        else:
            server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
            server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, [RECEIVER_EMAIL], msg.as_string())
        server.quit()
        print("邮件发送成功")
    except Exception as e:
        print(f"邮件发送失败: {e}")


def main():
    print(f"[{datetime.now()}] 开始抓取新闻...")
    articles = get_news()
    print(f"获取到 {len(articles)} 条新闻")

    report = classify(articles)
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    msg = f"📡 持仓监控简报 | {now}\n"
    msg += "=" * 40 + "\n\n"

    for sec in ["中证500", "电力", "港股", "纳斯达克"]:
        msg += f"📍 {sec}（持仓 {PORTFOLIO.get(sec, '?')} 元）：\n"
        if report[sec]:
            for line in report[sec][:4]:   # 每个板块最多显示 4 条
                msg += f"  {line}\n"
        else:
            msg += "  暂无相关新消息\n"
        msg += "\n"

    msg += "⚠️ 本简报由自动脚本生成，仅供参考，不构成投资建议。\n"

    subject = f"持仓简报 - {now}"
    send_email(subject, msg)
    print("任务完成")


if __name__ == "__main__":
    main()