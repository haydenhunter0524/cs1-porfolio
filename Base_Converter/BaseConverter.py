#BaseConverter.py



def base_conversion(number, base):
    new_number = 2
    converted_num = 0
    x = 0
    while new_number > 1 :
        
        new_number = number // base
        remainder = number % base
        converted_num += remainder * (10 ** x)
        x += 1
        number = new_number
        
    return converted_num

number = int(input("What number do you want converted?"))

base = int(input("What base do you want converted to?"))

if base > 9:
    print("\nError: this program only converts to bases 2, 3, 4, 5, 6, 7, 8, and 9")
    
elif base < 2:
    print("\nError: this program only converts to bases 2, 3, 4, 5, 6, 7, 8, and 9")
    
else:
    print(f"\n{number} converted to base {base} is: {base_conversion(number, base)}")

