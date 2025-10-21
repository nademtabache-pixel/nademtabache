while True:
    print("les symboles et les mots: ")
    print("operation:+ / * // - ")
    print("fonction: fonction_affine, fonction_lineaire, fonction_rationnelle ,fonction_exponentielle,fonction_logarithmique")
    print("equation: premier_degre , deuxieme_degre")
    print("systeme_2_inconnues")


    import math
    def resolution_de_systeme(a,b,c,d):
        
        
    
        y=(b*c)/a -d
        x=(-b/a)*y
        return x,y
    def fonction_exponentielle(a,n):
        print("{a}*e^(x)")
        print("la _limite_en_-infinie=0")
        print("la _limite_en_+infinie=+infinie")
        limite_en_n=a*math.exp(n)
        print("la limite en n est",limite_en_n)
        
    def fonction_logarithmique(n,b):
        print("log b(n)")
        k=0
        p=1
        while(p*b<=n):
            p=p*b
            k=k+1
        print("limite_en_+infinie=+infinie")
        print("limite_en_0=-infinie")
        limite_en_n=k
        print("la limite en ",n,"est",k)
    
    def fonction_quadratique(termes, n):
        print("a x^(n) +b x^(n-1)+...+c")
        terme_dominant = max(termes, key=lambda x: x[1])
        a_dominant, p_dominant = terme_dominant

        if a_dominant > 0:
            if p_dominant % 2 == 0:
                print("limite_+infinie = +infinie")
                print("limite_-infinie = +infinie")
            else:
                print("limite_+infinie = +infinie")
                print("limite_-infinie = -infinie")
        else:
            if p_dominant % 2 == 0:
                print("limite_+infinie = -infinie")
                print("limite_-infinie = -infinie")
            else:
                print("limite_+infinie = -infinie")
                print("limite_-infinie = +infinie")

        limite_en_n = 0
        for a, p in termes:
            limite_en_n += a * (n ** p)
        print("la limite en",n,"est",limite_en_n)

    def fonction_affine(a,b,n):
        if(a>0):
            print("limite_+infinie=+infinie")
            print("limite_-infinie=-infinie")
        else:
            print("limite_+infinie=-infinie")
            print("limite_-infinie=+infinie")
        limite_en_n=a*n+b
        print("la limite en ",n,"est",limite_en_n)

    def fonction_lineaire(a,n):
        print("a*n")
        if(a>0):
            print("limite_+infinie=+infinie")
            print("limite_-infinie=-infinie")
        else:
            print("limite_+infinie=-infinie")
            print("limite_-infinie=+infinie")
        limite_en_n=a*n
        print("la limite en ",n,"est",limite_en_n)

    def fonction_rationnelle(termes1, termes2, n):
        print("ax+b/cx+d")
        terme_dominant1 = max(termes1, key=lambda x: x[1])
        terme_dominant2 = max(termes2, key=lambda x: x[1])
        a_dominant, p_dominant = terme_dominant1
        c_dominant, k_dominant = terme_dominant2

        if p_dominant > k_dominant:
            if a_dominant > 0:
                print("limite_+infinie = +infinie")
                print("limite_-infinie = -infinie")
            else:
                print("limite_+infinie = -infinie")
                print("limite_-infinie = +infinie")
        elif p_dominant < k_dominant:
            print("limite_+infinie = 0")
            print("limite_-infinie = 0")
        else:
            if c_dominant != 0:
                print("limite_+infinie = ", a_dominant / c_dominant)
                print("limite_-infinie = ", a_dominant / c_dominant)
            else:
                print("Erreur : division par zéro")

        numerateur = sum(a * (n ** p) for a, p in termes1)
        denominateur = sum(c * (n ** k) for c, k in termes2)

        if denominateur != 0:
            limite_en_n = numerateur / denominateur
            print(f"la limite en {n} est {limite_en_n}")
        else:
            print(f"La fonction n'est pas définie en {n} (division par 0)")    

    type_traitement=input("voulez vous resoudre une equation ou faire une operation ou resoudre un systeme ou fonction: ")
    if(type_traitement=="operation"):
        
        somme=0
    
        multiplication=1
        operation=str(input("donnez le symbole d'operation:  /, // ,*,+,- "))
    
        if(operation=="+" or operation=="-" or  operation=="/" or  operation=="//" or operation=="*"):
            if(operation=="+"):
                n=int(input("donnez le nombre des elements: "))
            
        
                for i in range(1,n+1):
                    
                
                    x=float(input("donnez la valeur de x"))
                    somme=x+somme
        
    

            if(operation=="-"):
                n=int(input("donnez le nombre des elements: "))
                x1=int(input("donnez x1: "))
                soustraction=x1
                for i in range(2,n+1):
                    
                     x=float(input("donnez x"))
                     soustraction=soustraction-x
                            

                
                
                
    
   
    
            if(operation=="/"):
                x1=float(input("donnez x1: "))
                x2=float(input("donnez x2: "))
        
    
                division=x1/x2
        
            if(operation=="//"):
                x1=float(input("donnez x1: "))
                x2=float(input("donnez x2: "))
                division_ent=x1//x2
       
        
   
            if(operation=="*"):
                n=int(input("donnez le nombre des elements: "))
        
                for i in range (1,n+1):
                    x=float(input("donnez la valeur de x"))
                    multiplication=multiplication*x
        
            #affichage
            if(operation=="+"):
                print(somme)
            elif(operation=="-"):
                print(soustraction)
            elif(operation=="*"):
                print(multiplication)
            elif(operation=="/"):
                print(division)
            elif(operation=="//"):
                print(division_ent)
            else:
                print("impossible")
    
    if(type_traitement=="equation"):
        type_equation=input("voulez vous resoudre equation de premier_degre ou equation de deuxieme_degre: ")
        if(type_equation=="premier_degre"):
            a=float(input("donnez a: "))
            b=float(input("donnez b: "))
            x=-b/a
            print("la solution de l'equation est",x)
        elif(type_equation=="deuxieme_degre"):
            a=float(input("donnez a: "))
            b=float(input("donnez b: "))
            c=float(input("donnez c: "))
            delta=b*b-4*a*c
            if(delta>0):
                x1=(-b-delta**0.5)/2*a
                x2=(-b+delta**0.5)/2*a
                print("les solution est",x1,x2)
            elif(delta==0):
                x=-b/2*a
                print("la solution est",x)
            else:
                print("aucune solution")
     
    if(type_traitement=="systeme_2_inconnues"):
        a=int(input("donnez a: "))
        b=int(input("donnez b: "))
        c=int(input("donnez c: "))
        d=int(input("donnez d: "))
        print("les solutions de l'equation sont",resolution_de_systeme(a,b,c,d))
    if(type_traitement=="fonction"):
        
        type_fonction = input("voulez vous une fonction_affine ou fonction_lineaire ou fonction_quadratique ou fonction_rationnelle ou fonction_logarithmique ou fonction_exponentielle ")  
        if(type_fonction == "fonction_affine"):
            a = int(input("donnez a: "))
            b = int(input("donnez b:  "))
            n = int(input("donnez le nombre de limite:"))
        fonction_affine(a, b, n)

        if(type_fonction == "fonction_lineaire"):
            
            
            a = float(input("donnez a: "))
            n = float(input("donnez le nombre de limite: "))
            fonction_lineaire(a, n)

        if(type_fonction == "fonction_quadratique"):
            f = int(input("Nombre de termes du polynôme: "))
            n = float(input("Donnez la valeur de n: "))

            termes = []

            for i in range(f):
                print(f"--- Terme {i+1} ---")
                a = float(input("Donnez a: "))
                p = int(input("Donnez la puissance p: "))
                termes.append((a, p))

            fonction_quadratique(termes, n)
        if(type_fonction == "fonction_rationnelle"):
            f1 = int(input("Nombre de termes du numérateur: "))
            f2 = int(input("Nombre de termes du dénominateur: "))
            n = float(input("Donnez la valeur de n: "))
            termes1 = []
            for i in range(f1):
                
            
                 print(f"--- Terme {i+1} (numérateur) ---")
                 a = float(input("Donnez a: "))
                 p = int(input("Donnez la puissance p: "))
                 termes1.append((a, p))

                 termes2 = []
                 for i in range(f2):
                     print(f"--- Terme {i+1} (dénominateur) ---")
                     c = float(input("Donnez c: "))
                     k = int(input("Donnez la puissance k: "))
                     termes2.append((c, k))

            fonction_rationnelle(termes1, termes2, n)
        if(type_fonction=="fonction_logarithmique"):
            n=int(input("donnez n: "))
            b=int(input("donnez b: "))
            fonction_logarithmique(n,b)
        if(type_fonction=="fonction_exponentielle"):
            a=float(input("donnez a: "))
            n=float(input("donnez n: "))
            fonction_exponentielle(a,n)
    
 

    

     
        

   

    
