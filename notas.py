not1=int(input("Decime una nota"))
not2=int(input("Decime otra nota"))
not3=int(input("Decime otra nota"))
prom=((not1+not2+not3)/3)
if(not1 < 1) or (not1 > 10) or (not2 < 1) or (not2 > 10) or (not3 < 1) or (not3 > 10):
    print("error")
elif prom<6 and prom>=1:
    print("En proceso")
elif prom>=6 and prom<8:
    print("Suficiente")
elif prom>=8 and prom<=10:
        print("Avanzado")
