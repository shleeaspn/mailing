/* =========================================================
   상담 문의 폼 스타일
   ========================================================= */
* { box-sizing: border-box; }

html, body {
  margin: 0;
  padding: 0;
  background: #f3f4f6;
  font-family: "Malgun Gothic", "Apple SD Gothic Neo", "Noto Sans KR", Arial, sans-serif;
  color: #1f2937;
}

.wrap {
  max-width: 820px;
  margin: 40px auto;
  padding: 0 16px;
}

.page-title {
  font-size: 28px;
  font-weight: 700;
  margin: 0 0 6px;
}

.page-sub {
  margin: 0 0 24px;
  color: #6b7280;
  font-size: 14px;
}

.form-card {
  background: #fff;
  padding: 28px;
  border-radius: 12px;
  box-shadow: 0 4px 18px rgba(0,0,0,.06);
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 18px;
}

@media (max-width: 640px) {
  .row { grid-template-columns: 1fr; }
}

.field { display: flex; flex-direction: column; }
.field.full { width: 100%; }

label {
  font-size: 14px;
  font-weight: 600;
  color: #374151;
  margin-bottom: 8px;
}

.req { color: #ef4444; margin-left: 2px; }

/* 입력 공통 */
input[type="text"],
input[type="tel"],
input[type="email"],
select,
textarea {
  width: 100%;
  padding: 12px 14px;
  font-size: 14px;
  background: #f9fafb;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  outline: none;
  transition: border-color .15s, background .15s, box-shadow .15s;
  color: #111827;
  font-family: inherit;
}

input:focus, select:focus, textarea:focus {
  border-color: #2563eb;
  background: #eff6ff;
  box-shadow: 0 0 0 3px rgba(37,99,235,.15);
}

textarea { resize: vertical; min-height: 120px; }

/* select */
.select-wrap { position: relative; }
.select-wrap select {
  appearance: none;
  -webkit-appearance: none;
  padding-right: 38px;
  cursor: pointer;
}
.select-wrap .chev {
  position: absolute;
  right: 14px; top: 50%;
  transform: translateY(-50%);
  pointer-events: none;
  color: #6b7280;
  font-size: 14px;
}

/* 아이콘 입력 */
.input-with-icon { position: relative; }
.input-with-icon .icon {
  position: absolute;
  left: 12px; top: 50%;
  transform: translateY(-50%);
  color: #6b7280;
  font-size: 14px;
  pointer-events: none;
}
.input-with-icon input { padding-left: 36px; }

/* 동의 체크박스 */
.agree .check {
  display: flex; align-items: center; gap: 8px;
  font-size: 14px; font-weight: 500; color: #374151;
  margin-bottom: 0;
  cursor: pointer;
}
.agree input[type="checkbox"] {
  width: 16px; height: 16px;
  accent-color: #2563eb;
}

/* 버튼 */
.actions {
  display: flex; justify-content: flex-end; gap: 10px;
  margin-top: 4px;
}

.btn {
  display: inline-flex; align-items: center; justify-content: center;
  min-width: 120px; height: 44px;
  border-radius: 8px;
  font-size: 15px; font-weight: 600;
  border: 1px solid transparent;
  cursor: pointer;
  transition: background .15s, transform .05s;
}
.btn:active { transform: translateY(1px); }

.btn-ghost {
  background: #fff; color: #374151; border-color: #d1d5db;
}
.btn-ghost:hover { background: #f3f4f6; }

.btn-primary {
  background: #2563eb; color: #fff;
}
.btn-primary:hover { background: #1d4ed8; }
.btn-primary:disabled { background: #93c5fd; cursor: not-allowed; }

/* 스피너 */
.spinner {
  display: inline-block;
  width: 14px; height: 14px;
  margin-left: 8px;
  border: 2px solid rgba(255,255,255,.4);
  border-top-color: #fff;
  border-radius: 50%;
  animation: spin .8s linear infinite;
}
@keyframes spin { to { transform: rotate(360deg); } }

/* 결과 메시지 */
.result {
  padding: 12px 14px;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
}
.result.ok    { background: #ecfdf5; color: #065f46; border: 1px solid #a7f3d0; }
.result.fail  { background: #fef2f2; color: #991b1b; border: 1px solid #fecaca; }
