def almashu(harorat):
    c = lambda harorat: harorat* 9 / 5 + 32
    return c(harorat)
harorat = float(input("Haroratni kirkizing (C): "))
print(f"Fahrenheit: {almashu(harorat)}")
