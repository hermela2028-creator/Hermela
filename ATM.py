
balance = 1000.00

def calculate_withdrawal(withdrawal):
    if withdrawal > balance:
        print ("insufficient funds")
    if withdrawal== balance:
        print("Balance will be zero")    
    if withdrawal < balance:
        print("withdrawal successfull")
        new_balance = balance - withdrawal
        print(f"New balance: ${new_balance:.2f}")
print( "balance=1000.00")
amount = float(input("Enter the amount that you want to withdraw: "))    
calculate_withdrawal(amount)        
