def number_pattern(n):
    if(not isinstance(n, int)):
        return "Argument must be an integer value."
    if (n < 1 ):
        return "Argument must be an integer greater than 0."
    
    return " ".join(map(str, list(range(1,n+1))))

print(number_pattern(4))