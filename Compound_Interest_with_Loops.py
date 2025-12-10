#Program for calculating interest of the account and then seeing how many months it takes to get to amount

#Gotta get the Deposit Value
while True:
    try: #Need to make sure that value inputted is numeric
        fDeposit_value=float(input('Please enter your initial value: '))
        if fDeposit_value<=0: #if value is less than 0, reinput it
            print('Please enter a value greater than 0 ')
        else:

            break #Breaks if ValueError acheived, otherwise continues
    except:
            ValueError
            print('Please input numeric value, try again: ')

while True:
    try: #Need to make sure that value inputted is numeric
        fInterest_rate_percentage=float(input('What is your interest rate?: '))
        if fInterest_rate_percentage<=0:
            print('Please enter a value greater than 0 ')
        else:

            break #Breaks if ValueError acheived, otherwise continues
    except:
        ValueError
        print('Please input a numeric value, try again: ') #Display result

while True:
    try: #Need to make sure that value inputted is numeric
        iNumber_of_Months=int(input('Please enter the amount of months: '))
        if iNumber_of_Months<=0: # Condition If less than or equal to 0
            print('Please enter a value greater than 0 ')
        else:

            break
    except:
        ValueError
        print('Please input a numeric value, try again: ')

while True:
    try: #Need to make sure that value inputted is numeric
        fGoal=float(input('Please enter target goal for deposit: '))
        if fGoal<0:
            print('Please enter a value equal or greater than 0 ')
        else:

            break #Breaks if ValueError acheived, otherwise continues
    except:
        ValueError
        print('Please enter a numeric value, try again: ')

#calculating Monthly interest
fMonthly_interest_rate=(fInterest_rate_percentage/100)/12

iMonth=0 # Start counter for month
fInterest_for_month=fDeposit_value

while iMonth<iNumber_of_Months: # goal is to add months up
    fInterest_for_month=fInterest_for_month+fInterest_for_month*fMonthly_interest_rate
    iMonth+=1
    print(f'The new account balance for month {iMonth} is: ${fInterest_for_month:,.2f} ')
    
    
iMonth=0
fInterest_for_month=fDeposit_value
while fInterest_for_month<=fGoal:
    fInterest_for_month=fInterest_for_month+fInterest_for_month*fMonthly_interest_rate
    iMonth+=1


print(f'It will take {iMonth} months to reach to the target goal of {fGoal:,.2f} ')

    
            

    
        
        
        
