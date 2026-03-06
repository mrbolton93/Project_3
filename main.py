#Project No.: 3
#Author: Michael Bolton
#Description: This program reads info from provided files
#and creates and displays a list of cars in stock.

#Imports tools and steps modules
import tools
import steps

def main():
    
    print("Welcome to Domestic/imported Cars Application\n")
    
    #Creates master stock list to hold one list of domestic and one list of imported cars
    stock_list = [[], []]
    
    #Passess stock list and file name to tools to parse car info and print
    stock_list = tools.parse_car_info(f"{steps.step_1()}", stock_list)
    tools.print_stock(stock_list)
    
    #Passes stock list and file name to tools to add expected arrivals
    stock_list = tools.parse_car_info(f"{steps.step_2()}", stock_list)
    tools.print_stock(stock_list)
    
    #Shows stock after domestic price increase and raised import tax
    steps.step_3(stock_list)
    
    #Show stock of cars below 15000 sorted by price and total price of stock
    steps.step_4(stock_list)
    tools.stock_total(stock_list)

if __name__ == "__main__":
    main()