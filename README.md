# 상담 문의 폼 (Web Mail Sender)

이미지로 제공된 한국어 상담 문의 화면을 그대로 재현하고 **[보내기]** 버튼을 추가하여, 클릭 시 지정된 담당자 이메일로 문의 내용을 자동 발송하는 웹 애플리케이션입니다.

---

## 1. 폴더 구조

```
mail_form_app/
├── app.py                # Flask 백엔드 (SMTP 메일 발송)
├── requirements.txt
├── .env.example          # SMTP 환경변수 템플릿
├── templates/
│   └── index.html        # 문의 폼 HTML
└── static/
    ├── style.css         # 디자인
    └── app.js            # 폼 제출 로직
```

## 2. 설치

```bash
cd mail_form_app
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 3. SMTP 설정

`.env.example`을 `.env`로 복사한 뒤 본인의 메일 정보를 입력하세요.

```bash
cp .env.example .env
```

### Gmail 사용 시
1. Google 계정 → 보안 → **2단계 인증** 활성화
2. **앱 비밀번호** 발급 (16자리)
3. `.env`의 `SMTP_PASSWORD`에 해당 16자리 값을 입력

### 수신자 변경
`.env`의 `RECEIVER_EMAIL` 값을 원하는 담당자 주소로 변경하면 됩니다.
(기본값: `shlee@aspn.co.kr`)

## 4. 실행

```bash
python app.py
```

브라우저에서 **http://localhost:5000** 접속 → 폼 입력 후 **[보내기]** 클릭

## 5. 동작 흐름

```
[브라우저]                 [Flask 서버]                   [SMTP 서버]
   │   ── POST /api/send ──►   │                              │
   │                           │   ── login + sendmail ─────► │
   │                           │ ◄────── 250 OK ────────────  │
   │ ◄─ {ok:true, message} ──  │                              │
```

## 6. 보안 권장 사항
- `.env` 파일은 절대 Git에 커밋하지 마세요. (`.gitignore` 등록)
- 운영 환경에서는 `app.run(debug=False)` 로 변경하고 gunicorn/nginx 사용
- 스팸 방지를 위해 reCAPTCHA 또는 rate limit (Flask-Limiter) 적용을 권장
- HTTPS 환경에서 운영하세요.
