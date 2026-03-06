#Project No.: 3
#Author: Michael Bolton
#Description: This file contains the steps for the program

import cars_class as Car
import tools

def step_1():
    #Prompts user for initial stock file name, returns file name
    print("Step One:")
    
    file_name = input('Please enter a file name (with information about Cars in Stock): ')
    while True:
        try:
            with open(file_name) as stock_file:
                break
            
        except FileNotFoundError:
            print(f"File not found: {file_name}")
            file_name = input('Please enter a valid file name: ')
            
    print(f"Input file name for cars in stock: {file_name}\n")
            
    return file_name

def step_2():
    #Prompts user for expected arrivals file name, returns file name
    print("Step Two:")
    
    file_name = input('Please enter a file name (with information about Cars expected to arrive): ')
    while True:
        try:
            with open(file_name) as stock_file:
                break
            
        except FileNotFoundError:
            print(f"File not found: {file_name}")
            file_name = input('Please enter a valid file name: ')
            
    print(f"Input file name for cars expected to arrive: {file_name}\n")
        
    return file_name

def step_3(stock_list):
    #Increases price of domestic cars by 15% and increases tax on imported cars from Japan by 5%
    stock_list = stock_list
    print("Step Three:\n")
    
    for car in stock_list[0]:
        #Iterates through domestic cars and increases price by 15%
        Car.DomesticCar.price_increase(car)
        
    for car in stock_list[1]:
        #Iterates through imported cars and increases tax on those from Japan by 5%
        Car.ImportedCar.japan_tax(car)
        
    tools.print_stock(stock_list)

def step_4(stock_list):
    #Initiates sorting of stock by price
    
    tools.sort_stock(stock_list)