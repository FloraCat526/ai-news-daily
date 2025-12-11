import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List
from datetime import datetime


class EmailService:
    def __init__(self):
        self.qq_email = os.getenv("QQ_EMAIL")
        self.qq_auth_code = os.getenv("QQ_AUTH_CODE")

    async def send_daily_report(
        self, recipient: str, news_list: List[dict]
    ) -> bool:
        try:
            if not self.qq_email or not self.qq_auth_code:
                print("Email credentials not configured")
                return False

            html_content = self._generate_html(news_list)

            msg = MIMEMultipart("alternative")
            msg["Subject"] = f"AI 资讯日报 - {datetime.now().strftime('%Y年%m月%d日')}"
            msg["From"] = self.qq_email
            msg["To"] = recipient

            html_part = MIMEText(html_content, "html", "utf-8")
            msg.attach(html_part)

            server = smtplib.SMTP_SSL("smtp.qq.com", 465, timeout=10)
            server.login(self.qq_email, self.qq_auth_code)
            server.sendmail(self.qq_email, [recipient], msg.as_string())
            server.quit()

            print(f"Email sent to {recipient}")
            return True
        except Exception as e:
            print(f"Error sending email: {e}")
            return False

    def _generate_html(self, news_list: List[dict]) -> str:
        news_html = ""
        for i, news in enumerate(news_list, 1):
            summary = news.get("summary", "")
            if not summary:
                summary = f"<a href='{news.get('source_url')}'>查看原文</a>"

            news_html += f"""
            <tr>
                <td style="padding: 15px; border-bottom: 1px solid #e0e0e0;">
                    <h3 style="margin: 0 0 10px 0; color: #333;">
                        {i}. {news.get('title', '')}
                    </h3>
                    <p style="margin: 0 0 8px 0; color: #666; font-size: 13px;">
                        来源: {news.get('company', '未知')} |
                        评分: {news.get('importance_score', 0):.1f}
                    </p>
                    <p style="margin: 0 0 10px 0; color: #555; line-height: 1.6;">
                        {summary}
                    </p>
                    <a href="{news.get('source_url', '#')}" style="color: #1890ff; text-decoration: none;">
                        → 查看原文
                    </a>
                </td>
            </tr>
            """

        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <style>
                body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; }}
                .container {{ max-width: 600px; margin: 0 auto; padding: 20px; background: #f5f5f5; }}
                .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 8px; text-align: center; }}
                .header h1 {{ margin: 0; font-size: 24px; }}
                .content {{ background: white; border-radius: 8px; margin-top: 15px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }}
                table {{ width: 100%; border-collapse: collapse; }}
                .footer {{ text-align: center; margin-top: 15px; color: #999; font-size: 12px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>🤖 AI 资讯日报</h1>
                    <p style="margin: 10px 0 0 0; font-size: 14px;">
                        {datetime.now().strftime('%Y年%m月%d日 %A')}
                    </p>
                </div>

                <div class="content">
                    <table>
                        {news_html}
                    </table>
                </div>

                <div class="footer">
                    <p>
                        💌 由 AI 资讯日报助手自动生成<br>
                        <a href="#" style="color: #999;">取消订阅</a> |
                        <a href="#" style="color: #999;">反馈</a>
                    </p>
                </div>
            </div>
        </body>
        </html>
        """

        return html
