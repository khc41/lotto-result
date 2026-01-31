#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
로또 당첨번호 크롤러
동행복권 메인 홈페이지에서 최신 회차 당첨번호를 Selenium으로 스크래핑하여 JSON 파일로 저장
"""

import json
import re
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup


def get_latest_lotto_number():
    """
    동행복권 메인 홈페이지에서 최신 회차 당첨번호를 Selenium으로 스크래핑
    
    Returns:
        dict: 당첨번호 정보 (round, draw_date, numbers, bonus_number)
    """
    url = "https://www.dhlottery.co.kr/main"
    
    # Chrome 옵션 설정
    chrome_options = Options()
    chrome_options.add_argument('--headless')  # 브라우저 창 숨기기
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--window-size=1920,1080')
    chrome_options.add_argument('user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
    
    driver = None
    try:
        # WebDriver 초기화 (자동으로 ChromeDriver 다운로드)
        print("ChromeDriver 초기화 중...")
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        print("웹페이지 로딩 중...")
        driver.get(url)
        
        # lt645-list 요소가 로드될 때까지 명시적 대기
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "lt645-list")))
        
        # JavaScript가 완전히 실행되어 데이터가 채워질 때까지 추가 대기
        time.sleep(3)
        
        # 로또6/45 섹션 찾기 (swiper lt645 클래스)
        lt645_section = driver.find_element(By.CSS_SELECTOR, ".swiper.lt645")
        lt645_text = lt645_section.text
        
        # 회차 정보 추출
        round_match = re.search(r'(\d{3,4})회', lt645_text)
        if not round_match:
            raise Exception("회차 정보를 찾을 수 없습니다.")
        
        round_number = int(round_match.group(1))
        print(f"최신 회차: {round_number}회")
        
        # 추첨일 추출 (로또6/45 섹션에서만)
        draw_date = None
        # "2026.01.10" 형식 찾기
        date_match = re.search(r'(\d{4})\.(\d{1,2})\.(\d{1,2})', lt645_text)
        if date_match:
            year, month, day = date_match.groups()
            draw_date = f"{year}-{month.zfill(2)}-{day.zfill(2)}"
        else:
            # "2026년 01월 10일" 형식도 시도
            date_match = re.search(r'(\d{4})년\s*(\d{1,2})월\s*(\d{1,2})일', lt645_text)
            if date_match:
                year, month, day = date_match.groups()
                draw_date = f"{year}-{month.zfill(2)}-{day.zfill(2)}"
        
        if not draw_date:
            raise Exception("추첨일 정보를 찾을 수 없습니다.")
        
        # 당첨번호 추출 - Selenium으로 직접 요소 찾기
        lotto_lists = driver.find_elements(By.CLASS_NAME, "lt645-list")
        
        # 각 lt645-list에서 실제 숫자가 있는 것 찾기
        numbers = []
        bonus_number = None
        
        for lotto_list in lotto_lists:
            ball_elements = lotto_list.find_elements(By.CSS_SELECTOR, "span.lt-ball")
            temp_numbers = []
            temp_bonus = None
            
            for elem in ball_elements:
                num_text = elem.text.strip()
                if num_text.isdigit():
                    num = int(num_text)
                    if 1 <= num <= 45:
                        if len(temp_numbers) < 6:
                            temp_numbers.append(num)
                        else:
                            temp_bonus = num
                            break
            
            # 숫자가 7개(당첨번호 6개 + 보너스 1개) 모두 있으면 이게 올바른 데이터
            if len(temp_numbers) == 6 and temp_bonus is not None:
                numbers = temp_numbers
                bonus_number = temp_bonus
                break
        
        if len(numbers) != 6:
            raise Exception(f"당첨번호를 6개 찾지 못했습니다. (찾은 개수: {len(numbers)}개)")
        
        if bonus_number is None:
            raise Exception("보너스 번호를 찾을 수 없습니다.")
        
        result = {
            "round": round_number,
            "draw_date": draw_date,
            "numbers": numbers,
            "bonus_number": bonus_number
        }
        
        return result
        
    except Exception as e:
        raise Exception(f"웹 스크래핑 실패: {e}")
    finally:
        if driver:
            driver.quit()


def save_to_json(data, filename="lotto_result.json"):
    """
    당첨번호 데이터를 JSON 파일로 저장 (numbers 배열은 한 줄로)
    
    Args:
        data (dict): 저장할 당첨번호 데이터
        filename (str): 저장할 파일명
    """
    # JSON 문자열 생성 (들여쓰기 적용)
    json_str = json.dumps(data, ensure_ascii=False, indent=2)
    
    # numbers 배열을 한 줄로 변경
    import re
    # "numbers": [\n    숫자,\n    숫자...\n  ] 패턴을 찾아서 한 줄로 변경
    json_str = re.sub(
        r'"numbers":\s*\[\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\s*\]',
        r'"numbers": [\1, \2, \3, \4, \5, \6]',
        json_str
    )
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(json_str)
    
    print(f"✅ 당첨번호가 '{filename}' 파일로 저장되었습니다.")


def main():
    """메인 실행 함수"""
    print("🎰 로또 당첨번호 크롤러 시작...")
    
    try:
        # 최신 당첨번호 가져오기
        lotto_data = get_latest_lotto_number()
        
        # 결과 출력
        print(f"\n📊 {lotto_data['round']}회 당첨번호 ({lotto_data['draw_date']})")
        print(f"당첨번호: {lotto_data['numbers']}")
        print(f"보너스번호: {lotto_data['bonus_number']}\n")
        
        # JSON 파일로 저장
        save_to_json(lotto_data)
        
    except Exception as e:
        print(f"❌ 오류 발생: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())

