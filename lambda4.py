yuza = lambda a,b: (a*b if a>=0 and b>=0 else "Manfiy sonlar bolmaydi!")
a,b = map(float,input("A va B sonni kiriting: ").split())
print(yuza(a,b))