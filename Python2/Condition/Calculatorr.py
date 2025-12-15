def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b==0:
        return None
    return a/b

def mod(a,b):
    if b==0:
        return None
    return a%b

def get_number(prompt):
    while True:
        val=input(prompt)
        try:
            return float(val)
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def main():
    history=[]
    print("Welcome to Python Calculator!")
    
    while True:
        print("\nSelect operation:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Mod")
        print("6. Exit")
        
        choice=input("Enter your choice (1/2/3/4/5/6): ").strip()
        if choice=='6':
            break
        
        if choice not in {'1','2','3','4','5'}:
            print("Invalid choice. Please select a valid option.")
            continue
        
        num1=get_number("Enter first number: ")
        num2=get_number("Enter second number: ")
        
        if choice=='1':
            res=add(num1,num2)
            oprtn='+'
        elif choice=='2':
            res=subtract(num1,num2)
            oprtn='-'
        elif choice=='3':
            res=multiply(num1,num2)
            oprtn='*'
        elif choice=='4':
            res=divide(num1,num2)
            oprtn='/'
        elif choice=='5':
            res=mod(num1,num2)
            oprtn='%'
        
        if res is None:
            print("Error: Division or modulo by zero is not allowed.")
        else:
            # Round to 3 decimal places
            rounded=round(res,3)
            print(f"Result: {num1} {oprtn} {num2} = {rounded}")
            history.append(f"{num1} {oprtn} {num2} = {rounded}")
        
        cont=input("Do you want to perform another calculation? (yes/no): ").strip().lower()
        if cont not in ('yes','y'):
            break
    
    print("\nThank you for using the calculator!")
    if history:
        print("Calculation History:")
        for idx, record in enumerate(history,1):
            print(f"{idx}. {record}")

if __name__=="__main__":
    main()
