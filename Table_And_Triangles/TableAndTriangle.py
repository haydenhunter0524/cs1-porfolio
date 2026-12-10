#TableAndTriangles.py

rows = int(input("enter rows:"))

columns = int(input("enter columns:"))

if rows <= 0 :
    print("rows must be greater than zero")
    
elif rows > 80 :
    print("rows must be less than or equal to 80")
    
elif columns <= 0 :
    print("columns must be greater than zero")
    
elif columns > 80 :
    print("columns must be less than or equal to 80")
    
else:
    print(f'the following rectangle has {rows} rows an {columns} columns:')
    
    for number in range(rows):
        print("")
        for number2 in range(columns):
            print("*", end = "")
            
    else:
        print("\n")
        print(f"the following triangle has {rows} rows:\n")
        
        while rows > 0 :
            print("")
            for number4 in range(rows):
                print("*", end = "")
                
            rows -= 1