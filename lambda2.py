max_number = lambda a ,b: (a if a>b else b)
a,b = map(int,input("A va B sonni kiriting: ").split())
print(f"Katta son: {max_number(a,b)}")