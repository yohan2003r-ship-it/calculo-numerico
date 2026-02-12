import math #importamos la libreria  matematica
def derivada(f, h = 0.02): #definimos la funcion derivada que recibe una funcion f y un valor h para calcular la derivada utilizando la formula de la diferencia finita
    def _(x):
        return (f(x + h) - f(x))/h
    return _

def newtonRaphson(f, x, Er, N):
    Ea=Er+1     #Error Relativo Actual
    i=1         #Numero de Iteracion
    xi=0        #Aproximacion actual
    while ( (Ea>Er) & (i<N) ): #Mientras el error relativo actual sea mayor que el error relativo deseado y el numero de iteraciones sea menor que el numero de iteraciones deseado
        fd=derivada(f)
        xi = x - ( f(x) / fd(x) ) #Calculamos la nueva aproximacion utilizando la formula de Newton-Raphson
        Ea= abs( ( xi - x ) / xi) #Calculamos el error relativo aproximado utilizando la formula del error relativo
        if(i>1):
            print(f"|Iteración: {i} Aproximación: {xi : 4.4f} Error: {Ea : 4.4f}|")
        else:
            print(f"|Iteracion: {i} Aproximacion: {xi : 4.4f}|") #Imprimimos el numero de iteracion, la aproximacion actual y el error relativo aproximado
        x=xi
        i+=1 #Incrementamos el numero de iteracion
    return x

if __name__ == "__main__": #Definimos la funcion que queremos encontrar su raiz utilizando el metodo de Newton-Raphson
    f = lambda x: math.sin(x) - math.exp(-x) 
    print ("|El ultimo valor de Xi es: ",newtonRaphson(f, 0.5, 0.02, 10), "|")
    print("**************************************************")
