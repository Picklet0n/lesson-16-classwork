a = float(input("Please enter the amount paid here: "))
b = float(input("Please enter the percentage of the tip here: "))

def total_bill(amount_paid,tip_percent):
    total_bill = amount_paid*(1+0.01*tip_percent)
    total_bill = round(total_bill,2)
    print(f"Please Pay ${total_bill}")

total_bill(a,b)