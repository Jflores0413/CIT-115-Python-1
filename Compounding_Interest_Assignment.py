#Variable 1
fprincipal_investment=float(input('What is your initial investment?: '))
#Display Value
print(f'sYour initial investment is: $ {fprincipal_investment:,.2f}. ')

#Variable 2
fannual_interest_rate=float(input('sEnter your annual interest rate: '))
#Display Value
ftrue_annual_interest_rate=fannual_interest_rate/100.0
print(f'sYour annual interest rate is: {ftrue_annual_interest_rate}. ')

#Variable 3- changed the float to integer
icompounding_investment=int(input('How many times does the investment compound?: '))
#Display Value
print(f'sThe investment compounds: {icompounding_investment} times. ')
#Variable 4
flength_of_time=float(input('How many years will allow your value to earn interest?: '))
#Display Value 
print(f'sThe length of time invested is: {flength_of_time} years. ')

#calculating the future value- added parenthese and modify the calculation with a new variable
ffuture_value=fprincipal_investment*(1+ftrue_annual_interest_rate/icompounding_investment)**(icompounding_investment*flength_of_time)
#Display total future value

print(f'sAt the end of {flength_of_time} years, you will have: $ {ffuture_value:,.2f}' )
    

