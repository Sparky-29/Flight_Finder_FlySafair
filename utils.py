from datetime import timedelta, datetime

class DateRange:
    def __init__(self):
        self.start_date = ""
        self.end_date = ""
        self.day_count = 0
        
            
    def Fridays(self):
        
        while datetime.now().isoweekday() != 5:
            Friday = datetime.now() + timedelta(days=self.day_count)
            Friday_count = Friday.isoweekday()
            if Friday_count == 5:
                self.start_date = Friday.strftime("%d")
                return self.start_date
                # break
            self.day_count += 1
            
    def day(self):
        
        if self.day_count == 5:
            day = "Friday,"
            return day