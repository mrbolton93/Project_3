#Project No.: 3
#Author: Michael Bolton
#Description: Class for cars, including domestic and imported cars.
  
class Car:
    #Car superclass with basic attributes
    def __init__(self, brand, model, year, price, type):
        
        self.__brand = brand
        self.__model = model
        self.__year = int(year)
        self.__type = type
        self.__price = float(price)

    #Methods for getting and setting attributes
    def get_brand(self):
        return self.__brand
    
    def set_brand(self, brand):
        self.__brand = brand

    def get_model(self):
        return self.__model

    def set_model(self, model):
        self.__model = model

    def get_year(self):
        return self.__year

    def set_year(self, year):
        self.__year = year

    def get_type(self):
        return self.__type

    def set_type(self, type):
        self.__type = type

    def get_price(self):
        return self.__price
     
    def set_price(self, price):
        self.__price = price
    
    #Method for printing basiccar info    
    def print_info(self):
        print(f"{self.__brand:<11} {self.__model:<11} {self.__year:<6} {self.__type:<7} {self.__price:>10,.2f}", end="  ")
        
class ImportedCar(Car):
    #Subclass for imported cars, attributes for country and import tax
    def __init__(self, brand, model, year, type, price, country, tax):
        
        super().__init__(brand, model, year, type, price)
        
        self.__country = country
        self.__tax = float(tax)
        
    #Methods for getting and setting attributes
    def get_country(self):
        return self.__country
    
    def set_country(self, country):
        self.__country = country

    def get_tax(self):
        return self.__tax

    def set_tax(self, tax):
        self.__tax = tax
        
    #Method for increasing tax if the car is from Japan
    def japan_tax(self):
        
        if self.__country.upper() == "JAPAN":
            tax = self.get_tax()
            tax = tax + 5
            self.set_tax(tax)
            
    #Method for printing imported car info, including country and tax
    def print_info(self):
        
        super().print_info(), print(f"{self.__country:<8} {self.__tax:>4.0f}% ")

class DomesticCar(Car):
    #Subclass for domestic cars, attribute for state
    def __init__(self, brand, model, year, type, price, state):
        
        super().__init__(brand, model, year, type, price)
        
        self.__state = state
        
    #Methods for getting and setting attributes
    def get_state(self):
        
        return self.__state

    def set_state(self, state):
        
        self.__state = state
        
    #Method for increasing price by 15%   
    def price_increase(self):
        
        price = self.get_price()
        price = price * 1.15
        self.set_price(price)
        
    #Method for printing domestic car info, including state
    def print_info(self):
        
        super().print_info(), print(self.__state)

