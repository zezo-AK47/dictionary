from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def get_files_content(file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                lines = [line.strip() for line in file]
            if not lines:
                print(f"Warning: The file '{file_path}' is empty.")
            else:
                print(f"Successfully read {len(lines)} lines from '{file_path}'")
            return lines
        except FileNotFoundError:
            print(f"Error: File not found at '{file_path}'")
            return []
        except Exception as e:
            print(f"An error occurred: {e}")
            return []

def test():
    driver = webdriver.Chrome()
    
    driver.get("http://localhost/phpmyadmin/index.php?route=/table/change&db=dictionary&table=dictionary_terms")
    driver.maximize_window()
    WebDriverWait(driver, 10).until(EC.url_to_be("http://localhost/phpmyadmin/index.php?route=/table/change&db=dictionary&table=dictionary_terms"))
    print("Page loaded successfully.")
    time.sleep(1)
    
    IDs = get_files_content("e:\\xampp\\htdocs\\test\\output\\number.txt")
    terms = get_files_content("e:\\xampp\\htdocs\\test\\terms.txt")
    translation = get_files_content("e:\\xampp\\htdocs\\test\\translation.txt")
    definition = get_files_content("e:\\xampp\\htdocs\\test\\definition.txt")
    
    if not terms or not translation or not definition:
        
        print("One or more files are empty or not found. Exiting the test.")
        driver.quit()
        return
        
    elif len(terms) != len(translation) or len(terms) != len(definition):
        
        print("The number of terms, translations, and definitions do not match. Exiting the test.")
        driver.quit()
        return
        
    else:
        
        ids_field = driver.find_element(By.ID, "field_1_3")
        term_field = driver.find_element(By.ID, "field_2_3")
        translation_field = driver.find_element(By.ID, "field_3_3")
        definition_field = driver.find_element(By.ID, "field_4_3")
        submit_button = driver.find_element(By.CLASS_NAME, "btn-primary")

        # Check if all required fields are present
        if not ids_field or not term_field or not translation_field or not definition_field or not submit_button:
            
            print("One or more fields are missing in the form. Exiting the test.")
            driver.quit()
            return
            
        else:
            
            for id in IDs:

                if not id.isdigit():
                    print(f"Invalid ID found: {id}. Skipping this entry.")
                    continue
                ids_field.clear()
                term_field.clear()
                translation_field.clear()
                definition_field.clear()
                
                ids_field.send_keys(id)
                term_field.send_keys(terms[IDs.index(id)])
                translation_field.send_keys(translation[IDs.index(id)])
                definition_field.send_keys(definition[IDs.index(id)])
                # try:
                #     WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.CLASS_NAME, "btn-primary")))
                #     submit_button.click()
                #     print(f"Successfully inserted data for ID: {id}")
                # except Exception as e:
                #     print(f"An error occurred while inserting data for ID {id}: {e}")
                
        driver.quit()
    
if __name__ == "__main__":
    test()
