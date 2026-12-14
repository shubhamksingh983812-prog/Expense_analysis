# cook your dish here
#making expense analysis
print("welcome to expense analysis")

import csv
import os

if not os.path.exists("expense.csv"):
    with open("expense.csv","w",newline="") as file:
       writer = csv.writer(file)
       writer.writerow(["item","amount"])
    
while True:
    print("\n1. add your bills")
    print("\n2. view expenses and total")
    print("\n3. exit")
    choice = input("\nenter choice : ")
    
    if choice == "1":
        item = input("what things did you spent on : ")
        amount = float(input("how much did you spent : "))
        with open("expense.csv","a",newline="") as file:
            csv.writer(file).writerow([item,amount])
            print("saved !")
            
    elif choice == "2":
                total = 0
                with open("expense.csv",newline="") as file:
                  reader = csv.DictReader(file)
                  for row in reader:
                    print(f"{row['item']} : {float(row['amount']):.0f}")
                    total += float(row["amount"])
                print(f"total : {total:.0f}")
                    
    elif choice == "3":
                        print("bye bye ^-^")
                        break