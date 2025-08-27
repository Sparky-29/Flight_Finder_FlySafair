from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
from dotenv import load_dotenv
import utils

load_dotenv()

class flight_info():
    def __init__(self, origin, destination, departure):
        
        self.origin = origin
        self.destination = destination
        self.departure = departure
        self.return_date = "return_date"
        self.day = utils.DateRange().day()
        self.availability = ""
        self.cheap_flight = None
        
    def Safair(self):
        
        global driver
        driver_options = webdriver.ChromeOptions()
        driver_options.add_experimental_option("detach", True)
        driver = webdriver.Chrome(options=driver_options)
        driver.get("https://www.flysafair.co.za/flight/select")
        driver.maximize_window()
        time.sleep(5)
        
        cookie_consent = driver.find_element(By.CLASS_NAME, "cookie-consent")
        cookie_consent.find_element(By.CSS_SELECTOR, "button").click()
        time.sleep(1)
        
        edit_header = driver.find_elements(By.CLASS_NAME, "flight-menu-header__action")
        for edit in edit_header:
            edit.find_element(By.CSS_SELECTOR, "button").click()
            
        destination_inputs = driver.find_elements(By.CLASS_NAME, "criteria-form")
        
        for inputs in destination_inputs:
            
            if inputs.find_element(By.CSS_SELECTOR, "input"):
                one_way = inputs.find_element(By.ID, "search-type-oneway")
                one_way.click()
                time.sleep(1)
            
            origin = inputs.find_element(By.CSS_SELECTOR, 'input[placeholder="Please select origin"]')
            origin.send_keys(self.origin)
            time.sleep(1)
            origin.send_keys(Keys.ENTER)
            time.sleep(1)
            
            destination = inputs.find_element(By.CSS_SELECTOR, 'input[placeholder="Please select destination"]')
            destination.send_keys(self.destination)
            time.sleep(1)
            destination.send_keys(Keys.ENTER)
            time.sleep(1)
            
            dates = inputs.find_element(By.CSS_SELECTOR, 'input[placeholder="Select departure date"]')
            dates.click()
            # time.sleep(1)
            
            calender = inputs.find_elements(By.CLASS_NAME, "vc-pane-container")
            for week_days in calender:
                days = week_days.find_elements(By.CLASS_NAME, "vc-day")
                for day in days:
                    book = day.find_element(By.CSS_SELECTOR, "span")
                    if book.text == self.departure:
                        book.click()
                        time.sleep(1)
                        break

            # return_date = inputs.find_element(By.CSS_SELECTOR, 'input[placeholder="Please select return date"]')
            # return_date.send_keys(self.return_date)
            # time.sleep(1)
            
            button_form = inputs.find_elements(By.CLASS_NAME, "form-navigation__submit")
            for button in button_form:
                button.find_element(By.CSS_SELECTOR, "button").click()
                time.sleep(6)
                
            self.availability = driver.find_elements(By.CLASS_NAME, "availability-day")
                
                
    def find_cheapest_flight(self):
        
        for available in self.availability:
            prices = available.find_elements(By.CSS_SELECTOR, ".day-flight__top")
            # print(len(prices))
            for price in prices:
                # print(price.text)
                cheapest = price.find_elements(By.CSS_SELECTOR, "span")
                
                for cheap in cheapest:
                    # print(f"This is all text {cheap.text}")
                    if "R" in cheap.text:
                        # print(f"This is price{cheap.text}")
                        flight = float(cheap.text.replace("R", "").replace(",", ""))
                        # print(flight)
                        if self.cheap_flight == None:
                            self.cheap_flight = flight
                        elif flight < self.cheap_flight:
                            self.cheap_flight = flight
        
        return self.cheap_flight
                
                
    def click_cheap_flight(self, cheap):
        
        for available in self.availability:
            prices = available.find_elements(By.CSS_SELECTOR, ".day-flight__top")
            for price in prices:
                # print(price.text)
                click_flight = price.find_elements(By.CSS_SELECTOR, "span")
                
                for clicks in click_flight:
                    # print(clicks.text)
                    if "R" in clicks.text:
                        # print(clicks.text)
                        if clicks.text == "R {:,.2f}".format(cheap):
                            clicks.click()
                            time.sleep(1)
                            break
                    
                        elif clicks.text == "R {:.2f}".format(cheap):
                            clicks.click()
                            time.sleep(1)
                            break
        self.click_fares()
    
    def time_flight(self, early_late):
        
        if early_late == "early":
            for available in self.availability:
                top = available.find_element(By.CLASS_NAME, "day-flight__top")
                chosen = top.find_element(By.CSS_SELECTOR, "button")
                chosen.click()
                time.sleep(1)
        
        elif early_late == "late":
            for available in self.availability:
                bottom = available.find_elements(By.CLASS_NAME, "day-flight__top")[-1]
                chosen = bottom.find_element(By.CSS_SELECTOR, "button")
                chosen.click()
                time.sleep(1)
                
        self.click_fares()
                        
                        
    def click_fares(self):
        
        for available in self.availability:
            # print(available.text)
            fares = available.find_elements(By.XPATH, "//div[@class='fares-container']")
            for fare in fares:
                # print(fare.text)
                lite = fare.find_element(By.CLASS_NAME, "fare")
                if "Lite" in lite.text:
                    lite.click()
                    break