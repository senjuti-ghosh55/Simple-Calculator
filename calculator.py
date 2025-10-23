def add(n1,n2):
    return n1+n2
def subtract(n1,n2):
    return n1-n2
def multiply(n1,n2):
    return n1*n2
def divide(n1,n2):
    return n1/n2

operations={
    "+":add,
    "-":subtract,
    "*":multiply,
    "/":divide
}
def calculator():
    should_accumulate=True
    x=float(input("What is the first number?"))

    while should_accumulate:
    
        for symbol in operations:
            print(symbol)
        operation_symbol=input("Pick an operation:\t")
        num2=float(input("What is the next number?"))
        answer=operations[operation_symbol](x,num2)
        print(f"{x} {operation_symbol} {num2} = {answer}")

        new_input=input(f"type'y' to continue with {answer} or 'n' to do new calculation\t")

        if new_input=="y":
            x=answer
        else:
            should_accumulate=False
            print("\n"*5)
            calculator()

calculator()

 





            

