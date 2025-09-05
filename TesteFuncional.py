
import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestLoginFuncional(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(10)

    def test_CT_SD_001_login_valido_saucedemo(self):
        print("Executando: test_CT_SD_001_login_valido_saucedemo")
        driver = self.driver
        driver.get("https://www.saucedemo.com")

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        expected_url = "https://www.saucedemo.com/inventory.html"
        expected_title = "Swag Labs"
        
        WebDriverWait(driver, 10).until(EC.url_to_be(expected_url))
        
        self.assertEqual(driver.current_url, expected_url)
        self.assertEqual(driver.title, expected_title)
        print("Sucesso: Login no SauceDemo realizado com êxito.")

    def test_CT_TI_001_login_valido_theinternet(self):
        print("\nExecutando: test_CT_TI_001_login_valido_theinternet")
        driver = self.driver
        driver.get("https://the-internet.herokuapp.com/login")

        driver.find_element(By.ID, "username").send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        expected_url = "https://the-internet.herokuapp.com/secure"
        expected_message_text = "You logged into a secure area!"
        
        success_message = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "flash"))
        )

        self.assertIn(expected_message_text, success_message.text)
        self.assertEqual(driver.current_url, expected_url)
        print("Sucesso: Login no The Internet realizado com êxito.")

    def test_CT_PA_001_login_valido_practicetestautomation(self):
        print("\nExecutando: test_CT_PA_001_login_valido_practicetestautomation")
        driver = self.driver
        driver.get("https://practicetestautomation.com/practice-test-login/")

        driver.find_element(By.ID, "username").send_keys("student")
        driver.find_element(By.ID, "password").send_keys("Password123")
        driver.find_element(By.ID, "submit").click()

        expected_url = "https://practicetestautomation.com/logged-in-successfully/"
        expected_message_text = "Congratulations student. You successfully logged in!"

        success_message_element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "strong"))
        )

        self.assertEqual(driver.current_url, expected_url)
        self.assertIn(expected_message_text, success_message_element.text)
        print("Sucesso: Login no PracticeTestAutomation realizado com êxito.")

    def test_CT_OH_001_login_valido_orangehrm(self):
        print("\nExecutando: test_CT_OH_001_login_valido_orangehrm")
        driver = self.driver
        driver.get("https://opensource-demo.orangehrmlive.com/")

        wait = WebDriverWait(driver, 20)

        wait.until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys("Admin")
        driver.find_element(By.NAME, "password").send_keys("admin123")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        expected_url_substring = "/web/index.php/dashboard/index"
        
        wait.until(EC.url_contains(expected_url_substring))
        
        dashboard_header = wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//h6[text()='Dashboard']")
        ))

        self.assertIn(expected_url_substring, driver.current_url)
        self.assertTrue(dashboard_header.is_displayed())
        print("Sucesso: Login no OrangeHRM Demo realizado com êxito.")

    def tearDown(self):
        time.sleep(2)
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
