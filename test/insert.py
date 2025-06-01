from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test():
    driver = webdriver.Chrome()
    
    driver.get("http://localhost/")
    WebDriverWait(driver, 10).until(EC.url_changes("http://localhost/insert.php"))
    
    terms = []
    
    def get_files_content(file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                lines = [line.strip() for line in file]
            return lines
        except FileNotFoundError:
            print(f"Error: File not found at '{file_path}'")
            return
        except Exception as e:
            print(f"An error occurred: {e}")
            return
    
    terms:list = get_files_content("e:\\xampp\\htdocs\\test\\terms.txt")
    
    term_field = driver.find_element(By.ID, "term")
    print(term_field)
    
if __name__ == "__main__":
    test()
