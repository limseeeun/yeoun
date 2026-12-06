# 여운 (YEOUN) 풀스택 MVP

과거 카카오톡 TXT 대화 기록에서 특정 발신자의 말투와 표현을 분석하고, 관련 기록을 검색해 AI 대화를 제공하는 실행 가능한 웹 서비스입니다.

## 기술 스택

`FastAPI` `Python` `JavaScript` `PostgreSQL` `JWT` `OAuth 2.0` `Nginx` `Docker`

## 현재 구현

- 이메일 회원가입·로그인, bcrypt 비밀번호 해시, JWT 인증
- 카카오·Google·NAVER OAuth 계정 생성 및 로그인
- AI 인물 생성 및 기록 사용 권한 확인
- UTF-8/CP949/EUC-KR 카카오톡 TXT 파싱
- 발신자 자동/수동 선택, 표현 빈도와 평균 문장 길이 분석
- 과거 기록 검색 + OpenAI 호환 Chat Completions API 응답
- AI API 키 누락/장애 시 기록 기반 로컬 응답 자동 전환
- 대화 이력 PostgreSQL 저장
- 인물 및 계정 데이터 영구 삭제
- 원본 TXT 파일 비보관(메모리에서 파싱 후 폐기)
- 반응형 프론트엔드, Nginx 리버스 프록시, Docker Compose
- API 문서 및 헬스체크

## 실행

Docker Desktop을 실행한 뒤 이 폴더에서:

```powershell
Copy-Item .env.example .env
docker compose up -d --build
```

브라우저: `http://localhost:8090`

API 문서: `http://localhost:8090/api/docs`

중지:

```powershell
docker compose down
```

DB 데이터까지 완전히 지우려면 명시적으로 `docker compose down -v`를 실행해야 합니다.

## AI 연결

`.env`에서 아래 값을 설정합니다.

```env
OPENAI_API_KEY=your-key
OPENAI_MODEL=gpt-4.1-mini
OPENAI_BASE_URL=https://api.openai.com/v1
```

키가 없거나 API가 일시적으로 실패하면 업로드한 기록을 근거로 한 로컬 응답 모드가 사용됩니다.

## 소셜 로그인 연결

각 제공사 개발자 콘솔에서 웹 애플리케이션을 만든 뒤 `.env`에 키를 입력합니다.

```env
PUBLIC_BASE_URL=http://localhost:8090
FRONTEND_URL=http://localhost:8090
KAKAO_CLIENT_ID=
KAKAO_CLIENT_SECRET=
GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=
NAVER_CLIENT_ID=
NAVER_CLIENT_SECRET=
```

개발자 콘솔에 등록할 콜백 주소:

```text
카카오  http://localhost:8090/api/auth/oauth/kakao/callback
Google http://localhost:8090/api/auth/oauth/google/callback
NAVER  http://localhost:8090/api/auth/oauth/naver/callback
```

운영 배포 시 `localhost:8090`을 실제 HTTPS 도메인으로 바꾸고 `PUBLIC_BASE_URL`, `FRONTEND_URL`도 동일한 도메인으로 변경합니다. 키를 추가한 뒤에는 `docker compose up -d --build --force-recreate`로 컨테이너를 다시 생성해야 합니다.

## 카카오톡 내보내기

카카오톡 대화방에서 대화 내보내기 → 텍스트 파일을 선택합니다. 테스트용 형식은 [sample-kakao.txt](sample-kakao.txt)를 참고하세요.

## 디렉터리

```text
yeoun-service/
├─ frontend/            # 브라우저 SPA
├─ backend/app/         # FastAPI, 인증, 파서, 대화 API
├─ nginx/               # 정적 파일 + API 프록시
├─ docker-compose.yml   # PostgreSQL / API / Web
├─ .env.example
└─ sample-kakao.txt
```

## 검증

```powershell
node --check frontend/app.js
docker compose config --quiet
docker compose exec -T backend python app/smoke_test.py
```

스모크 테스트는 별도의 테스트 사용자를 생성해 회원가입 → 인물 생성 → TXT 업로드 → 채팅 → 목록 조회를 검증합니다.

## 공개 운영 전에 반드시 할 일

현재 구성은 로컬 또는 제한된 베타에 바로 사용할 수 있는 MVP입니다. 불특정 다수에게 공개하거나 결제를 받기 전에는 다음 작업이 별도로 필요합니다.

- `.env`의 DB 비밀번호와 `SECRET_KEY`를 충분히 긴 무작위 값으로 교체
- HTTPS 도메인, 방화벽, 자동 백업 및 복구 훈련
- Alembic 스키마 마이그레이션과 운영/스테이징 환경 분리
- 이메일 인증, 비밀번호 재설정, 로그인 속도 제한과 계정 잠금
- 앱스토어/플레이스토어 인앱 결제 또는 결제사 웹훅 검증
- 개인정보 처리방침, 이용약관, 보존 기간, 동의 철회 절차
- 상대방 동의 검증 및 제3자 개인정보 자동 마스킹
- 악성 파일, 프롬프트 인젝션, 자해·의존 유도 표현에 대한 안전성 평가
- 중앙 로그, 오류 추적, 메트릭, 알림과 관리자 감사 로그
- 외부 보안 점검 및 한국 개인정보보호법 관련 전문 법률 검토

AI 재현은 실제 인물의 현재 생각이나 의사를 나타내지 않습니다.
