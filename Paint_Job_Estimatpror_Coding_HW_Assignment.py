import math
# Create Float Input Function

def getFloatInput(sPrompt): 
     while True:
         try:
             sInput=input(sPrompt + ': ')
             fValue=float(sInput)
             if fValue<=0:
                print('Please enter a value above 0. ') 
             else:
                 return fValue
         except ValueError: #except value works for entering letters instead of numbers
             print('Please input a numeric value. ')

#Setting up other Functions
def getGallonsOfPaint(fSquare_Feet_Wall, fFeet_P_Gallon_Paint ):
     fAmount_of_Paint_Cans=math.ceil(fSquare_Feet_Wall/fFeet_P_Gallon_Paint)
     return fAmount_of_Paint_Cans

def getLaborHours(fLabor_Hours_P_Gallon, fAmount_of_Paint_Cans):
     fHours_For_Painting_Wall=fLabor_Hours_P_Gallon*fAmount_of_Paint_Cans
     return fHours_For_Painting_Wall

def getLaborCost(fHours_For_Painting_Wall,  fPainting_Hourly_Charge):
     fTotal_Labor_Cost_For_Wall= fHours_For_Painting_Wall*fPainting_Hourly_Charge
     return fTotal_Labor_Cost_For_Wall

def getPaintCost(fAmount_of_Paint_Cans, fPaint_Price):
     fTotal_Paint_Cost= fAmount_of_Paint_Cans*fPaint_Price
     return fTotal_Paint_Cost

def getSalesTax(sState_of_job):
     if sState_of_job=='MA':
          fTax_rate=.0625
     elif sState_of_job=='CT':
          fTax_rate=.06
     elif sState_of_job=='ME':
          fTax_rate=.085
     elif sState_of_job=='NH':
          fTax_rate=.0
     elif sState_of_job=='RI':
          fTax_rate=.07
     elif sState_of_job=='VT':
          fTax_rate=.06
     else:
          fTax_rate=0
     return fTax_rate

def showCostEstimate(fAmount_of_Paint_Cans,
                     fHours_For_Painting_Wall, fTotal_Paint_Cost,
                     fTotal_Labor_Cost_For_Wall,
                     fTax_rate, sLast_name):
     
      fSubtotal= fTotal_Paint_Cost+ fTotal_Labor_Cost_For_Wall
      fTaxAmount= fSubtotal*fTax_rate
      fTotalCost= fSubtotal + fTaxAmount

      #Display Results
      print(f'Gallons of paint: {fAmount_of_Paint_Cans} ')
      print(f'Hours of labor: {fHours_For_Painting_Wall} ')
      print(f'Paint charges: ${fTotal_Paint_Cost:,.2f} ')
      print(f'Labor charges: ${fTotal_Labor_Cost_For_Wall:,.2f} ')
      print(f'Tax: ${fTaxAmount:,.2f} ')
      print(f'The total cost of the project: ${fTotalCost:,.2f} ')
     
     #File output (Not Sure why it did not see the values: See bottom of comments)
      with open(f'{sLast_name}_PaintJobOutput.txt', 'w') as fileWith:
          
          fileWith.write(f'The amount of gallons of paint needed is: {fAmount_of_Paint_Cans}\n ')
          fileWith.write(f'Total Hours of labor for painting the wall is: {fHours_For_Painting_Wall}\n ')
          fileWith.write(f'Total cost of paint is: ${fTotal_Paint_Cost:,.2f}\n ')
          fileWith.write(f'Total labor cost would be: ${fTotal_Labor_Cost_For_Wall:,.2f}\n ')
          fileWith.write(f'The subtotal is: ${fSubtotal:,.2f}\n ')
          fileWith.write(f'Tax for cost is: ${fTax_rate:,.2f}\n ')
          fileWith.write(f'The total cost for this project will be: ${fTotalCost:,.2f}\n ')
          
          print(f' File: {sLast_name}_PaintJobOutput.text was created ')
#line 68, in <module>
#with open(f'{sLast_name}_PaintJobOutput.txt', 'w') as fileWith:
#NameError: name 'sLast_name' is not defined
#Code works when this portion is Commented.

     
def main(): # Prompts
     sState_of_job=input('Please select a State via initials: ') #User Inputs
     sLast_name=input('Please enter your Last Name: ') #User Inputs
     fSquare_Feet_Wall=getFloatInput('Please enter square feet of wall: ')
     print(f'The square feet of the wall is: {fSquare_Feet_Wall} ')
     fPaint_Price=getFloatInput('Please enter the paint price: ')
     print(f'The paint price is: {fPaint_Price} ')
     fFeet_P_Gallon_Paint=getFloatInput('Please enter the amount of feet per gallon: ')
     print(f'The amount of feet per gallon of paint is: {fFeet_P_Gallon_Paint} ')
     fLabor_Hours_P_Gallon=getFloatInput('How long does it take per gallon of paint?: ')
     print(f'The amount of hours required per gallon of paint is: {fLabor_Hours_P_Gallon} ')
     fPainting_Hourly_Charge=getFloatInput('Please enter rate per hour: ')
     print(f'The amount charged per hour is: {fPainting_Hourly_Charge} ')

     #Now to calculate with functions
     fAmount_of_Paint_Cans=getGallonsOfPaint(fSquare_Feet_Wall, fFeet_P_Gallon_Paint )
     fHours_For_Painting_Wall=getLaborHours(fLabor_Hours_P_Gallon, fAmount_of_Paint_Cans)
     fTotal_Labor_Cost_For_Wall=getLaborCost(fHours_For_Painting_Wall,  fPainting_Hourly_Charge)
     fTotal_Paint_Cost=getPaintCost(fAmount_of_Paint_Cans, fPaint_Price)
     fTax_rate=getSalesTax(sState_of_job)

     #Output
     showCostEstimate(fAmount_of_Paint_Cans,
                     fHours_For_Painting_Wall, fTotal_Paint_Cost,
                     fTotal_Labor_Cost_For_Wall,
                     fTax_rate, sLast_name)
main() 
