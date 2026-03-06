#Project No.: 3
#Author: Michael Bolton
#Description: Provides tools for parsing car info, printing stock, sorting stock, and calculating total price of stock.

import cars_class as Car

def parse_car_info(file_name, stock_list):
    #Opens file name and establishes lists for domestic and imported cars
    with open(file_name) as stock_file:
    
        domestic_list = stock_list[0]
        imported_list = stock_list[1]
            
        for line in stock_file:
                
            #For each line, establishes list to store car info
            car_info = []
                
            #Splits each line into list of attributes
            car_info = line.strip().split(" ")
                
            if car_info[0] == "D":
                #If first attribute is D, creates a domestic car object and adds to list
                new_car = Car.DomesticCar(car_info[1], car_info[2], car_info[3], car_info[4], car_info[5], car_info[6])
                domestic_list.append(new_car)
                    
            else:
                #If first attribute is not D, creates an imported car object and adds to list
                new_car = Car.ImportedCar(car_info[1], car_info[2], car_info[3], car_info[4], car_info[5], car_info[6], car_info[7])
                imported_list.append(new_car)
                    
        #Appends both lists to stock list and returns stock list
        stock_list.append(domestic_list)
        stock_list.append(imported_list)
            
        return stock_list

def print_stock(stock_list):
    #Funtion to print stocko_list into readable format
    
    print("Imported Cars:")
    #Iterates through imported cars and prints info
    for car in stock_list[1]:
        car.print_info()
    print()
    
    print("Domestic Cars:")
    #Iterates through domestic cars and prints info
    for car in stock_list[0]:
        car.print_info()
    print()
    
    #Establishes count of cars in each list and prints count and total
    i_count = len(stock_list[1])
    d_count = len(stock_list[0])
    
    print(f"Number of Imported Cars: {i_count}")
    print(f"Number of Domestic Cars: {d_count}")
    print(f"Total: {i_count + d_count}")
    print()
    
def sort_stock(stock_list):
    #Creates filtered list to sort cars by price
    
    filtered_list = []
    
    for car in stock_list[1]:
        #Iterates through imported cars and adds those with price less than or equal to 15000 to filtered list
        if Car.Car.get_price(car) <= 15000:
            filtered_list.append(car)
            
    for car in stock_list[0]:
        #Iterates through domestic cars and adds those with price less than or equal to 15000 to filtered list
        if Car.Car.get_price(car) <= 15000:
            filtered_list.append(car)
            
    #Establishes counter for sorting purposes        
    i = 0
    
    #Loop wil iterate until index of last item is reached
    while i < len(filtered_list) - 1:
        
        #If car price is gre4ater than next car, stores current car in temp
        if Car.Car.get_price(filtered_list[i]) > Car.Car.get_price(filtered_list[i + 1]):
            temp = filtered_list[i]
            #Swaps current car with next car
            filtered_list[i] = filtered_list[i + 1]
            #Swaps next car with temp, which is current car
            filtered_list[i + 1] = temp
            i = 0
            
        else:
            #If current car price is not greater than next car, moves to next index
            i += 1
            
    print("Filter price less than 15000.0 ")
    #Iterates through filtered list and prints info for each car
    for car in filtered_list:
        car.print_info()
        
    print()
    print(f"Number of cars: {len(filtered_list)}\n")
    
def stock_total(stock_list):
    #Initiates total to track total price of stock
    total = 0
    
    for car in stock_list[1]:
        #Iterates through imported cars and adds price with sales and import tax to total
        car_price = Car.Car.get_price(car) + (Car.Car.get_price(car) * Car.ImportedCar.get_tax(car) / 100)
        price_with_tax = car_price + (car_price * 0.06)
        total += price_with_tax
        
    for car in stock_list[0]:
        #Iterates through domestic cars and adds price with sales tax to total
        price_with_tax = Car.Car.get_price(car) + (Car.Car.get_price(car) * 0.06)
        total += price_with_tax
        
    print(f"Total price of cars in stock: ${total:,.2f}")