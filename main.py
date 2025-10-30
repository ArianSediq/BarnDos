from time import sleep
import math


def start_screen ():
    welcome()
    print("1) Calculate dosage")
    print("2) Quit program")
    choice = input("Choose a option (1/2): \n")

    while True:
        if choice == "2":
            quit()
        elif choice == "1":
            user_input_list = user_input()
            result = formula(user_input_list)
            print_result(result)
            quit()
        else:
            # Try again
            print("Invalid input, please try again") 

def welcome ():
    print("--------------------")
    print("  Welcome BarnDos™")
    print("--------------------")

def quit():
    print("Thank you for using BarnDos")
    sleep(1)
    exit()

def user_input ():
    
    user_input_list = {
        "age" : int(input("Input the childs age: ")),
        "weight" : int(input("Input the childs weight in kg: ")),
        "medicine" : input("Choose medicine (Alvedon / Ipren): ").lower(),
        "form" : input ("Choose the form (Liquid / Tablet): " ).lower()
    }

    return user_input_list

def formula (user_input_list):

    if user_input_list["medicine"] == "alvedon":
        if user_input_list["form"] == "liquid": # Alt make functions for more modularity
            constant = 0.5
            unit = "ml"
        else:
            constant = 12.5
            unit = "mg"
    else: # medicine == ipren
        if user_input_list["form"] == "liquid":
            constant = 0.8
            unit = "ml"
        else:
            constant = 7.5
            unit = "mg"
    
    if user_input_list["age"] < 2:
        age_factor = 0.8
        dosage = f"{int(user_input_list['weight'] * constant * age_factor)} {unit}"

    elif user_input_list["age"] >= 2 & user_input_list["age"] <= 6:
        age_factor = 1
        dosage = f"{int(user_input_list['weight'] * constant * age_factor)} {unit}"

    else: # age > 6
        age_factor = 1.2
        dosage = f"{int(user_input_list['weight'] * constant * age_factor)} {unit}"
    
    result = {
            "dosage" : dosage,
            "interval" : "4-6 hours" if user_input_list["medicine"] == "alvedon" else "6-8 hours",
            "max" : max_per_day(user_input_list),
            "form" : user_input_list["form"],
            "medicine" : user_input_list["medicine"]
        }
    return result


def max_per_day (user_input_list):
    if user_input_list["age"] < 2:
        return 3
    else:
        return 4

def print_result (result):
    print("----- Result -----")
    print(f"Medcine: {result["medicine"]} - {result["form"]}")
    print(f"Dosage: {result["dosage"]} every {result["interval"]}")
    print(f"Maximum dosages per day: {result["max"]} ")

start_screen()
