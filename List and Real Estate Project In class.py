#Real estate Analyzer

#Prompt Use for a proper sales value and then return a float
#Keep prompting until we get a valid float
def getFloatInput(sprompt):
    while True:
        s_user_input=(sprompt + ' ')
        #Show prompt and read a line from user
        #I added a space for readability

        try:
            #attempt to convert string to a float
            f_value=float(input(s_user_input))
            if f_value<=0:
                print('Please enter a number greater than 0 ')
                continue
            
            return f_value
        
        except ValueError:
            print('Please input a numeric value')

def getMedian(l_sorted_values):
    #compute median of a sorted list
    #determine how many items are in the list
    i_count=len(l_sorted_values)#count items in our list
    #defensive programming
    if i_count==0:
        raise ValueError('Median is undefined for empty list')
    #intergar midpoint
    
    i_mid=i_count//2 # Checking to see the middle of the list

    if i_count % 2 ==1:
        return  float(l_sorted_values[i_mid])
    
    f_left_middle= l_sorted_values[i_mid-1]
    f_right_middle= l_sorted_values[I_mid]
    fmedian=(f_left_middle + f_right_middle)/2.0
    return f_median

def get_yes_no(sprompt):
    while True:
        s_answer=input(sprompt + ' ').strip()

        if s_answer in ('Y', 'y'):
            return True
        elif s_answer in ('N', 'n'):
            return False #kicks us out of the loop

def main():
    print('REAL ESTATE< ANALYZER')

    #create a list

    l_sales=[]
        #input Loop for all entries
    while True:
        f_sales_price=getFloatInput('Enter Property value: ')
        l_sales.append(f_sales_price)
        b_another=get_yes_no('Enter a value Y or N')
        if not b_another: #error
            break
    #sort from smallest up
    l_sales.sort()
    #print a header
    print(f'\n With {len(l_sales)} entries: ')

    for i_index, f_value in enumerate(l_sales, start=1):
        print(f'Property {i_index} ${f_value:,.2f}')
    #Min values
        f_min= min(l_sales)

        #Max value
        f_max=max(l_sales)
        #Sum
        f_total= sum(l_sales)
        #average
        f_average=f_total/len(l_sales)
        #median
        f_median=getMedian(l_sales)

        #Commission
        f_commission= f_total *0.03

        #Output
        print(f'Minimum: ${f_min:,.2f}')
        print(f'Maximum: ${f_max:,.2f}')
        print(f'Total: ${f_total:,.2f}')
        print(f'Average: ${f_average:,.2f}')
        print(f'Median: ${f_median:,.2f}')
        print(f'Commission: ${f_commission:,.2f}')
main()
                
