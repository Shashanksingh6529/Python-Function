print("Radhe Radhe")

def calculate_factorial(n):

    Fact = 1
    for i in range(1,n+1):
        Fact*=i
    return Fact
    
n = int(input("Please Enter The N Number !! "))
print(calculate_factorial(5))