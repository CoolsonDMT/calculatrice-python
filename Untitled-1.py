while True :
    nbre1 = float(input(f"Quel est le nombre 1 : ")) # demander le premier nombre 
    nbre2 = float(input(f"Quel est le nombre 2 : ")) # demander le deuxième nombre
    calc = input("Comment tu calcules (*, +, -, /): ") # demander l'opérateur

    if calc == "q":
        break

    if calc == "*" : 
        print(nbre1*nbre2) 
    elif calc == "+": 
        print(nbre1 + nbre2) 
    elif calc == "-": 
        print(nbre1 - nbre2) 
    elif calc == "/": 
        print(nbre1 / nbre2) 
    else : 
        print("Erreur : Operateur inconnu !")
