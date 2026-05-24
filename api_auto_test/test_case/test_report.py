import requests
import smtplib
import re
from email.mime.text import MIMEText
from email.header import Header
import xml.etree.ElementTree as ET
import os
from datetime import datetime

# ========== 邮箱配置 ==========
SMTP_SERVER = "smtp.163.com"
SMTP_PORT = 465
SENDER_EMAIL = "15800598839@163.com"
SENDER_PASSWORD = "AJxCAcKjAW3GYUES"   # 授权码
RECEIVER_EMAIL = "1550430042@qq.com"

# ========== 监控板块及其对应的行情代码（腾讯财经接口）==========
# 格式： "显示名称": "代码"
QUOTE_CODES = {
    "中证500": "sh000905",
    "电力ETF": "sh561580",
    "港股ETF": "hk513660",
    "纳斯达克ETF": "sz513300",
    "白酒": "sh512690",      # 白酒ETF
    "债券": "sh511260",      # 十年国债ETF
    "电池": "sz159755",      # 电池ETF
}

# ========== RSS 源（暂时不可用，用模拟数据代替）==========
RSS_FEEDS = []

def get_real_time_quotes():
    """通过腾讯财经接口获取实时行情，返回字典 {名称: {price, change_pct}}"""
    quotes = {}
    for name, code in QUOTE_CODES.items():
        try:
            url = f"http://qt.gtimg.cn/q={code}"
            resp = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
            if resp.status_code == 200 and resp.text:
                match = re.search(r'="(.+?)"', resp.text)
                if match:
                    fields = match.group(1).split('~')
                    price = float(fields[3]) if len(fields) > 3 else 0
                    change_pct = float(fields[32]) if len(fields) > 32 else 0
                    quotes[name] = {"price": price, "change_pct": change_pct}
                else:
                    quotes[name] = {"price": 0, "change_pct": 0, "error": "解析失败"}
            else:
                quotes[name] = {"price": 0, "change_pct": 0, "error": f"HTTP {resp.status_code}"}
        except Exception as e:
            quotes[name] = {"price": 0, "change_pct": 0, "error": str(e)}
    return quotes

def get_news():
    """获取新闻（模拟数据，可后续替换为真实RSS）"""
    mock_news = [
        {"title": "中证500指数今日上涨0.8% 中小盘表现活跃", "description": "", "pub_date": ""},
        {"title": "电力板块迎政策利好 绿电交易规模扩大", "description": "", "pub_date": ""},
        {"title": "港股科技股反弹 恒生科技指数涨2%", "description": "", "pub_date": ""},
        {"title": "纳斯达克期货上涨 市场预期美联储暂停加息", "description": "", "pub_date": ""},
        {"title": "白酒板块午后拉升 贵州茅台涨超3%", "description": "", "pub_date": ""},
        {"title": "债券市场平稳 十年期国债收益率微降", "description": "", "pub_date": ""},
        {"title": "电池行业迎利好 新能源车销量超预期", "description": "", "pub_date": ""},
    ]
    return mock_news

def clean_html(text):
    if not text:
        return ""
    clean = re.sub(r'<[^>]+>', '', text)
    clean = re.sub(r'\s+', ' ', clean).strip()
    return clean

def fetch_rss(url, timeout=15):
    """抓取RSS（保留供后续使用）"""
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

def classify(articles):
    """按关键词分类新闻，板块与监控板块保持一致"""
    report = {
        "中证500": [],
        "电力": [],
        "港股": [],
        "纳斯达克": [],
        "白酒": [],
        "债券": [],
        "电池": []
    }
    sector_map = {
        "中证500": ["中证500", "中小盘", "中证 500", "ZZ500"],
        "电力": ["电力", "电网", "绿电", "公用事业", "发电", "能源"],
        "港股": ["港股", "恒生", "港股通", "H股", "恒指"],
        "纳斯达克": ["纳斯达克", "美联储", "科技股", "美股", "纳指"],
        "白酒": ["白酒", "茅台", "五粮液", "泸州老窖", "酒类"],
        "债券": ["债券", "国债", "利率", "债市", "央行"],
        "电池": ["电池", "锂电池", "新能源车", "宁德时代", "固态电池"]
    }
    for art in articles:
        content = art["title"] + art["description"]
        for sector, kws in sector_map.items():
            if any(k.lower() in content.lower() for k in kws):
                if any(w in content for w in ["涨", "利好", "突破", "飙升", "新高"]):
                    emoji = "🟢"
                elif any(w in content for w in ["跌", "暴跌", "利空", "风险", "紧张"]):
                    emoji = "🔴"
                else:
                    emoji = "⚪"
                report[sector].append(f"{emoji} {art['title']}")
                break
    return report

def send_email(subject, body):
    """发送邮件"""
    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = Header(subject, "utf-8")
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL
    try:
        server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, timeout=30)
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, [RECEIVER_EMAIL], msg.as_string())
        server.quit()
        print("✅ 邮件发送成功")
    except Exception as e:
        print(f"❌ 邮件发送失败: {e}")

def main():
    print(f"[{datetime.now()}] 开始生成板块监控简报...")

    # 1. 获取实时行情
    quotes = get_real_time_quotes()
    
    # 2. 获取新闻
    articles = get_news()
    print(f"获取到 {len(articles)} 条新闻")
    
    # 3. 分类新闻
    news_report = classify(articles)
    
    # 4. 构建邮件内容
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    msg_body = f"📊 板块监控简报 | {now}\n"
    msg_body += "=" * 50 + "\n\n"
    
    # 行情部分 + 分析建议
    msg_body += "🔹 实时行情与建议 🔹\n"
    msg_body += "-" * 40 + "\n"
    for sec in QUOTE_CODES.keys():
        if sec in quotes:
            q = quotes[sec]
            if "error" in q:
                msg_body += f"{sec}：获取失败 ({q['error']})\n"
            else:
                arrow = "📈" if q['change_pct'] >= 0 else "📉"
                msg_body += f"{sec}：{q['price']:.2f}  {arrow} {q['change_pct']:+.2f}%\n"
                # 分析建议
                if q['change_pct'] >= 3:
                    msg_body += f"   → 💡 分析建议：大涨{q['change_pct']:.1f}%，可小减\n"
                elif q['change_pct'] < 0:
                    msg_body += f"   → 💡 分析建议：下跌{q['change_pct']:.1f}%，建议继续观察\n"
                else:
                    msg_body += f"   → 💡 分析建议：小幅波动，保持关注\n"
        else:
            msg_body += f"{sec}：暂无数据\n"
        msg_body += "\n"
    
    # 新闻部分
    msg_body += "🔹 板块相关新闻 🔹\n"
    msg_body += "-" * 40 + "\n"
    for sec in news_report.keys():
        msg_body += f"📍 {sec}：\n"
        if news_report[sec]:
            for line in news_report[sec][:4]:
                msg_body += f"  {line}\n"
        else:
            msg_body += "  暂无相关新闻\n"
        msg_body += "\n"
    
    msg_body += "⚠️ 本简报由自动脚本生成，仅供参考，不构成投资建议。\n"
    
    subject = f"板块监控简报 - {now}"
    send_email(subject, msg_body)
    print("任务完成")

if __name__ == "__main__":
    main()