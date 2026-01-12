# 🎰 로또 당첨번호 크롤러

동행복권 사이트에서 최신 로또 당첨번호를 가져와 JSON 파일로 저장하는 Python 크롤러입니다.

## 📌 프로젝트 개요

- **목적**: 동행복권 API에서 최신 로또 당첨번호 자동 조회 및 저장
- **언어**: Python 3.x
- **API**: https://www.dhlottery.co.kr/common.do?method=getLottoNumber&drwNo={회차}

## 🎯 기능

- ✅ 최신 회차 당첨번호 자동 조회
- ✅ JSON 형식으로 저장
- ✅ UTF-8 인코딩 및 들여쓰기 적용
- ✅ 에러 처리 및 사용자 친화적 메시지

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
  "round": 1234,
  "draw_date": "2025-01-11",
  "numbers": [1, 2, 3, 4, 5, 6],
  "bonus_number": 7
}
```

### 필드 설명

| 필드 | 타입 | 설명 |
|------|------|------|
| `round` | int | 로또 회차 번호 |
| `draw_date` | string | 추첨일 (YYYY-MM-DD 형식) |
| `numbers` | array | 당첨번호 6개 (오름차순) |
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

📊 1202회 당첨번호 (2025-12-13)
당첨번호: [5, 12, 21, 33, 37, 40]
보너스번호: 7

✅ 당첨번호가 'lotto_result.json' 파일로 저장되었습니다.
```

## ⚠️ 주의사항

- 인터넷 연결이 필요합니다
- Chrome 브라우저가 설치되어 있어야 합니다 (ChromeDriver는 자동 설치)
- JavaScript 렌더링을 위해 Selenium을 사용하므로 실행 시간이 몇 초 소요됩니다
- 동행복권 웹사이트의 HTML 구조가 변경되면 코드 수정이 필요할 수 있습니다

## 📝 라이센스

MIT License

