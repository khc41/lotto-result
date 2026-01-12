# 🎰 로또 당첨번호 크롤러

동행복권 사이트에서 최신 로또 당첨번호를 가져와 JSON 파일로 저장하는 Python 크롤러입니다.

## 📌 프로젝트 개요

- **목적**: 동행복권 메인 홈페이지에서 최신 로또6/45 당첨번호 자동 조회 및 저장
- **언어**: Python 3.x
- **방식**: Selenium을 이용한 웹 스크래핑 (JavaScript 동적 렌더링 페이지)
- **데이터 소스**: https://www.dhlottery.co.kr/main

## 🎯 기능

- ✅ 동행복권 메인 페이지에서 최신 회차 자동 감지
- ✅ 로또6/45 전용 데이터 추출 (lt645 섹션)
- ✅ 회차 번호, 추첨일, 당첨번호, 보너스번호 자동 수집
- ✅ JSON 형식으로 깔끔하게 저장 (UTF-8, 들여쓰기)
- ✅ ChromeDriver 자동 설치 및 관리
- ✅ 사용자 친화적 진행 상황 출력

## 📂 파일 구조

```
/
├── lotto_crawler.py    # 메인 스크립트
├── requirements.txt    # 의존성 패키지
├── README.md          # 문서
└── lotto_result.json  # 결과 파일 (자동 생성)
```

## 🔧 설치 방법

### 1. 의존성 설치

```bash
pip install -r requirements.txt
```

또는 직접 설치:

```bash
pip install selenium webdriver-manager beautifulsoup4
```

**참고**: `webdriver-manager`가 자동으로 ChromeDriver를 다운로드하므로 별도 설치가 필요 없습니다.

## ▶️ 실행 방법

```bash
python lotto_crawler.py
```

## 📄 출력 형식

`lotto_result.json` 파일이 다음 형식으로 생성됩니다:

```json
{
  "round": 1206,
  "draw_date": "2026-01-10",
  "numbers": [1, 3, 17, 26, 27, 42],
  "bonus_number": 23
}
```

### 필드 설명

| 필드 | 타입 | 설명 |
|------|------|------|
| `round` | int | 로또6/45 회차 번호 |
| `draw_date` | string | 추첨일 (YYYY-MM-DD 형식) |
| `numbers` | array | 당첨번호 6개 (추첨된 순서대로) |
| `bonus_number` | int | 보너스 번호 |

## 🔧 기술 스택

| 구분 | 선택 |
|------|------|
| 언어 | Python 3.x |
| 웹 스크래핑 | `selenium`, `beautifulsoup4` |
| ChromeDriver 관리 | `webdriver-manager` |
| JSON 처리 | 내장 `json` 모듈 |

## 💡 사용 예시

```bash
$ python lotto_crawler.py
🎰 로또 당첨번호 크롤러 시작...
ChromeDriver 초기화 중...
웹페이지 로딩 중...
최신 회차: 1206회

📊 1206회 당첨번호 (2026-01-10)
당첨번호: [1, 3, 17, 26, 27, 42]
보너스번호: 23

✅ 당첨번호가 'lotto_result.json' 파일로 저장되었습니다.
```

### 생성된 JSON 파일 내용

```json
{
  "round": 1206,
  "draw_date": "2026-01-10",
  "numbers": [1, 3, 17, 26, 27, 42],
  "bonus_number": 23
}
```

## 🔍 작동 원리

1. **Selenium WebDriver 초기화**
   - `webdriver-manager`가 자동으로 ChromeDriver 다운로드 및 설치
   - Headless 모드로 브라우저 실행

2. **동행복권 메인 페이지 접속**
   - https://www.dhlottery.co.kr/main 페이지 로드
   - JavaScript 렌더링 완료까지 대기

3. **로또6/45 섹션 파싱**
   - `lt645` 클래스 섹션에서 데이터 추출
   - 회차 번호 자동 감지 (1~2000 범위)
   - 추첨일 파싱 (YYYY.MM.DD 형식)

4. **당첨번호 추출**
   - `lt645-list` 내의 `lt-ball` 요소들에서 숫자 추출
   - 처음 6개: 당첨번호
   - 마지막 1개: 보너스 번호

5. **JSON 파일 저장**
   - UTF-8 인코딩, 들여쓰기 2칸
   - `lotto_result.json` 파일로 저장

## ⚠️ 주의사항

- 인터넷 연결이 필요합니다
- Chrome 브라우저가 설치되어 있어야 합니다
  - ChromeDriver는 `webdriver-manager`가 자동으로 설치
  - 첫 실행 시 ChromeDriver 다운로드로 시간이 조금 더 소요될 수 있음
- JavaScript 렌더링을 위해 Selenium 사용 → 실행 시간 약 5~10초
- 동행복권 웹사이트의 HTML 구조 변경 시 코드 수정 필요

## 🐛 트러블슈팅

### ChromeDriver 오류
```bash
# webdriver-manager 재설치
pip install --upgrade webdriver-manager
```

### SSL 경고 무시
코드에 이미 headless 모드가 설정되어 있어 대부분의 경고는 무시됩니다.

### 페이지 로딩 실패
- 인터넷 연결 확인
- 동행복권 사이트 접속 가능 여부 확인
- 방화벽 설정 확인

## 📝 라이센스

MIT License

