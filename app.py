"""
상담 문의 폼 - 메일 발송 웹 애플리케이션
====================================================
- Flask 기반 웹 서버
- HTML 폼에서 입력받은 내용을 SMTP로 지정된 메일 주소에 발송
- 환경변수 또는 .env 파일에서 SMTP 정보를 읽음

실행 방법:
    1) pip install flask python-dotenv
    2) .env 파일 작성 (아래 .env.example 참고)
    3) python app.py
    4) 브라우저에서 http://localhost:5000 접속
"""

import os
import smtplib
import ssl
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr
from datetime import datetime

from flask import Flask, render_template, request, jsonify

# .env 로드 (선택)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

app = Flask(__name__)

# =========================================================
# SMTP 설정 - 환경변수에서 로드 (기본값은 Gmail 기준)
# =========================================================
SMTP_HOST       = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT       = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER       = os.getenv("SMTP_USER", "")             # 발신자 계정 (예: yourname@gmail.com)
SMTP_PASSWORD   = os.getenv("SMTP_PASSWORD", "")         # Gmail 앱 비밀번호 등
SMTP_USE_TLS    = os.getenv("SMTP_USE_TLS", "true").lower() == "true"

# 수신자 (문의를 받을 담당자 메일)
RECEIVER_EMAIL  = os.getenv("RECEIVER_EMAIL", "shlee@aspn.co.kr")
SENDER_NAME     = os.getenv("SENDER_NAME", "상담 문의 폼")


# =========================================================
# 라우팅
# =========================================================
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/send", methods=["POST"])
def send_mail():
    """폼 데이터를 받아서 메일을 발송하는 API"""
    data = request.get_json(silent=True) or request.form.to_dict()

    # 필수 항목 검증
    required_fields = ["solution", "name", "affiliation", "phone", "email", "message"]
    missing = [f for f in required_fields if not (data.get(f) or "").strip()]
    if missing:
        return jsonify({
            "ok": False,
            "message": f"다음 항목을 입력해 주세요: {', '.join(missing)}"
        }), 400

    # 메일 내용 구성
    subject = f"[상담 문의] {data['solution']} - {data['name']}님"
    html_body = build_html_body(data)
    text_body = build_text_body(data)

    try:
        send_email(
            subject=subject,
            html_body=html_body,
            text_body=text_body,
            reply_to=data["email"].strip(),
        )
    except Exception as e:
        app.logger.exception("메일 발송 실패")
        return jsonify({
            "ok": False,
            "message": f"메일 발송 중 오류가 발생했습니다: {e}"
        }), 500

    return jsonify({
        "ok": True,
        "message": "문의가 정상적으로 접수되었습니다. 빠른 시일 내에 답변드리겠습니다."
    })


# =========================================================
# 헬퍼 함수
# =========================================================
def build_text_body(data: dict) -> str:
    return (
        f"■ 상담 솔루션 : {data.get('solution','')}\n"
        f"■ 성명       : {data.get('name','')}\n"
        f"■ 소속/직급  : {data.get('affiliation','')}\n"
        f"■ 연락처     : {data.get('phone','')}\n"
        f"■ Email      : {data.get('email','')}\n"
        f"■ 접수 시각  : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        f"\n■ 문의내용\n{data.get('message','')}\n"
    )


def build_html_body(data: dict) -> str:
    def esc(v):
        return (str(v)
                .replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
                .replace("\n", "<br>"))
    return f"""
    <div style="font-family:'Malgun Gothic',Arial,sans-serif;max-width:640px;
                margin:auto;border:1px solid #e5e7eb;border-radius:8px;overflow:hidden">
      <div style="background:#1f3a8a;color:#fff;padding:16px 20px;font-size:18px;font-weight:600">
        새 상담 문의가 접수되었습니다
      </div>
      <table style="width:100%;border-collapse:collapse">
        <tbody>
          <tr><td style="padding:10px 16px;background:#f9fafb;width:130px">상담 솔루션</td>
              <td style="padding:10px 16px">{esc(data.get('solution',''))}</td></tr>
          <tr><td style="padding:10px 16px;background:#f9fafb">성명</td>
              <td style="padding:10px 16px">{esc(data.get('name',''))}</td></tr>
          <tr><td style="padding:10px 16px;background:#f9fafb">소속/직급</td>
              <td style="padding:10px 16px">{esc(data.get('affiliation',''))}</td></tr>
          <tr><td style="padding:10px 16px;background:#f9fafb">연락처</td>
              <td style="padding:10px 16px">{esc(data.get('phone',''))}</td></tr>
          <tr><td style="padding:10px 16px;background:#f9fafb">Email</td>
              <td style="padding:10px 16px">
                <a href="mailto:{esc(data.get('email',''))}">{esc(data.get('email',''))}</a>
              </td></tr>
          <tr><td style="padding:10px 16px;background:#f9fafb;vertical-align:top">문의내용</td>
              <td style="padding:10px 16px;line-height:1.6">{esc(data.get('message',''))}</td></tr>
          <tr><td style="padding:10px 16px;background:#f9fafb">접수 시각</td>
              <td style="padding:10px 16px">{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</td></tr>
        </tbody>
      </table>
    </div>
    """


def send_email(subject: str, html_body: str, text_body: str, reply_to: str = ""):
    """SMTP를 통해 메일 발송"""
    if not SMTP_USER or not SMTP_PASSWORD:
        raise RuntimeError(
            "SMTP_USER / SMTP_PASSWORD 환경변수가 설정되지 않았습니다. "
            ".env 파일을 확인하세요."
        )

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"]    = formataddr((SENDER_NAME, SMTP_USER))
    msg["To"]      = RECEIVER_EMAIL
    if reply_to:
        msg["Reply-To"] = reply_to

    msg.attach(MIMEText(text_body, "plain", "utf-8"))
    msg.attach(MIMEText(html_body, "html", "utf-8"))

    context = ssl.create_default_context()

    if SMTP_PORT == 465:
        # SSL 방식
        with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, context=context, timeout=20) as server:
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.sendmail(SMTP_USER, [RECEIVER_EMAIL], msg.as_string())
    else:
        # STARTTLS 방식 (일반적으로 587)
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=20) as server:
            server.ehlo()
            if SMTP_USE_TLS:
                server.starttls(context=context)
                server.ehlo()
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.sendmail(SMTP_USER, [RECEIVER_EMAIL], msg.as_string())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
