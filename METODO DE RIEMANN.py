import math #importamos la libreria matematica 

def integralRieman(f,a,b,n):
	area = 0 #inicializamos acumulador
	h = (b-a)/n #buscamos el valor de h
	for i in range(n): #iteramos n veces para calcular el area de cada subintervalo
		area+= f(a+i*h)*h#calculamos el area utilizando la formula de la suma de Riemann y acumulamos el resultado
	return area #calculamos el area utilizando la formula de la suma de Riemann y retornamos el resultado

f=lambda x: x / (x**2 + 1) #definimos la funcion que queremos integrar

def resultadoRieman(f,a,b,n): #definimos la funcion resultadoRieman que recibe la funcion, el intervalo y el numero de subintervalos
    Rieman = integralRieman(f,a,b,n) #calculamos el valor de la integral utilizando la funcion integralRieman
    print("|Valor Aproximado: ",Rieman, "|") # imprimimos el resultado de la integral aproximada utilizando la suma de Riemann
    print("**************************************************")
    return Rieman

if __name__ == '__main__':
    resultadoRieman(f,0,1,4)