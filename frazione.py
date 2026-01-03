class Frazione:
    
    def __init__(self, numeratore, denominatore):
        if denominatore == 0:
            raise ValueError("Il denominatore non può essere zero.")
        
        if numeratore*denominatore <0:
            self.__n=-abs(numeratore) #salviamo il segno della frazione nel nominatore
        else:
            self.__n = abs(numeratore) 
        
        self.__d= abs(denominatore)
        
    def __str__(self):
        return f"{self.__n}/{self.__d}"
    
    def __MCD(self,a,b):
        if b==0:
            return a #se b è 0 ritorniamo a come MCD
        else:
            while a%b !=0:
                resto = a%b
                a=b
                b=resto
            return b #ritorniamo l'ultimo divisore che ci ha dato resto 0
        
    def calcola_val(self):
        return float(self.__n/self.__d)
    
    def semplifica(self):
        #l algoritmo di Euclide necessita del numero più grande come primo parametro
        mcd=0
        if abs(self.__n) > abs(self.__d):
            mcd = self.__MCD(abs(self.__n), abs(self.__d))
        else:
            mcd = self.__MCD(abs(self.__d), abs(self.__n))

        fraz_sempl= Frazione(int(self.__n/mcd), int(self.__d/mcd))
        return fraz_sempl #ritorniamo la frazione semplificata

    def somma(self, fraz_r): #fraz_r = frazione da sommare
        fraz= Frazione(self.__n*fraz_r.__d + fraz_r.__n*self.__d, self.__d*fraz_r.__d)
        return fraz.semplifica() #ritorniamo la frazione gia semplificata
    
    def sottrai(self, fraz_r):
        fraz= Frazione(self.__n*fraz_r.__d - fraz_r.__n*self.__d, self.__d*fraz_r.__d)
        return fraz.semplifica() #analogo alla somma
    
    def moltiplica(self, fraz_r):
        fraz= Frazione(self.__n*fraz_r.__n, self.__d*fraz_r.__d)
        return fraz.semplifica() 
    
    def dividi(self, fraz_r):
        if fraz_r.__n ==0:
            raise ValueError("Impossibile dividere per una frazione con numeratore 0.")
        
        fraz= Frazione(self.__n*fraz_r.__d, self.__d*fraz_r.__n)
        return fraz.semplifica()
