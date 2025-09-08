import time
import datetime
def integrate_app():
    condition=True
    while condition:
        
        print("Welcome.What do you want to do?:\n")
        print("1)Register New Product")
        print("2)Register New Saving")
        print("3)Show Total Expenses")
        print("4)Summarize savings per week")
        selection = input()
        selection=int(selection)
        if not isinstance(selection,int) and selection <1 or selection > 5:
            print("Invalid selection. Try again")
            continue
        if selection == 5 :
            print("Good Bye")
            condition=False
        else:
            match selection:
                case 1:
                    track_prducts()
                case 2:
                    pass
                case 3:
                    pass
                case 4:
                    pass
    
            
            
import json
from pathlib import Path
            
            
def expense_tracker(product_info:list):
    path_file="financiall_tracker.json"
    file_to_create=Path(path_file)
    file_to_create.touch(exist_ok=True)
    ## TODO persist product info
    try:
        with open("financiall_tracker.json","r") as f:
            data= f.read()
            if not isinstance(data,dict):
                data={}
    except json.JSONDecodeError as e:
        print(e)
        data={}
    
    if not "product_tracker" in data:
        data["product_tracker"]=[]
    
    new_product={key:value for key,value in product_info}
    print(new_product)



def track_prducts():

    condition=""

    while condition != "exit":

        product_info=input("Save your product:\nIntroduce Name,price,quentitie and categorie separated by ,")
        product_info_list=product_info.split(",")
        
        current_date=datetime.datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
        if len(product_info) < 4 :
            print("Invalid product info. Try again")
            continue
        else:
            product_info_list.append(current_date)
            feature_name=["product_name","price","quantitie","categorie","date"]
            for i,feature in enumerate(product_info_list):
                product_info_list[i]=(feature_name[i],feature)
            
            expense_tracker(product_info_list)
            next=input("Do you want save any other product?\nYes\nNo")
            if next == "No" or next == "no":
                condition="exit"
        
integrate_app()