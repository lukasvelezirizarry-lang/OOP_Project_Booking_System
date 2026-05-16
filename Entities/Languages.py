from abc import ABC, abstractmethod

class language(ABC):
    @abstractmethod
    def get_months(self):
        pass
    def get_months_number(self, month_name):
         pass
class lithuanian(language):
    def __init__(self, month_number):
        self._month_number = month_number

    def get_months(self):
        months = {
            1: "Sausis",
            2: "Vasaris",
            3: "Kovas",
            4: "Balandis",
            5: "Gegužė",
            6: "Birželis",
            7: "Liepa",
            8: "Rugpjūtis",
            9: "Rugsėjis",
            10: "Spalis",
            11: "Lapkritis",
            12: "Gruodis"
        }
        return months.get(self._month_number, "Invalid month number") 
    
    def get_months_number(self, month_name):
        months = {
            "Sausis": 1,
            "Vasaris": 2,
            "Kovas": 3,
            "Balandis": 4,
            "Gegužė": 5,
            "Birželis": 6,
            "Liepa": 7,
            "Rugpjūtis": 8,
            "Rugsėjis": 9,
            "Spalis": 10,
            "Lapkritis": 11,
            "Gruodis": 12
        }
        return months.get(month_name, "Invalid month name")
    

class english(language):
        def __init__(self):
            super().__init__("English")

        def get_months(self, month_number):
            months = {
                1: "January",
                2: "February",
                3: "March",
                4: "April",
                5: "May",
                6: "June",
                7: "July",
                8: "August",
                9: "September",
                10: "October",
                11: "November",
                12: "December"
            }
            return months.get(month_number, "Invalid month number")
        def get_months_number(self, month_name):
            months = {
                "January": 1,
                "February": 2,
                "March": 3,
                "April": 4,
                "May": 5,
                "June": 6,
                "July": 7,
                "August": 8,
                "September": 9,
                "October": 10,
                "November": 11,
                "December": 12
            }
            return months.get(month_name, "Invalid month name")
    
