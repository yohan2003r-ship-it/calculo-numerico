import math #importa la biblioteca 

def signo(f,a,b):
    return (f(a)*f(b))

def Biseccion(f, a, b, Es, NI):#aplicamos el metodo de biseccion 
    Ea = 100  # Error aproximado relativo
    I = 1  # Contador del número de iteraciones comienza en 1
    Actual = 0  # Punto medio actual comienza en 0
    Previa = 0  # Punto medio anterior comienza en 0
    
    if (signo(f,a,b) < 0): #verifica si existe la raiz 

        while (I < NI) & (Ea > Es): # mientras no se pase de las iteraciones y el error sea mayor que la tolerancia 
            Previa = Actual #actualizamos el punto medio anterior
            Actual = (a + b) / 2
            if (f(Actual) * f(b) < 0): #verifica si la raiz esta entre el punto medio y el extremo derecho
                a = Actual
            else:
                b = Actual #si la raiz esta entre el punto medio y el extremo izquierdo
            if I > 1:
                Ea = math.fabs(((Actual - Previa) / Actual)) # calculamos el error
                print(f"|Iteracion: {I} Punto medio: {Actual : 4.4f} Error: {Ea : 4.4f}|")
            else:
                print("|Iteracion: ",I,", Punto medio: ",Actual)
            I += 1
        print("**************************************************")
        return Actual
    else:
        print ("No existe el intervalo")
        
if __name__ == '__main__':
	f = lambda x: math.sin(x)-math.exp(-x) #estamos evaluando la funcion 
	Biseccion(f, 0, 1, 0.05, 20)