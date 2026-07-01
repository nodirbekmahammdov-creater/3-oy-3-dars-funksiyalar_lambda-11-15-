type_number = lambda son: ("Musbat" if son > 0 else "Manfiy" if son < 0 else "Nol")
son = float(input("Sonni kiriting: "))
print(f"Bu son {type_number(son)}")