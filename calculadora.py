#solicitar los numeros al usuario y convertirlos a float a (para permitir decimales)
print ("__CALCULADORA INTERACTIVA ---")
numero1 = float (input("por favor, ingresa el primer numero: "))
numero2 = float (input( "por favor , ingresa el segundo numero"))

# 2. Realizar las operaciones matematicas
suma = numero1 + numero2
resta = numero1 - numero2
multiplicacion = numero1  * numero2
# El módulo (%) calcula el residuo/resto de la división entera
# Usamos una condicional simple por si el segundo número es 0 (evitar error de división por cero)

if numero2 != 0:
    modulo = numero1 % numero2
else:
    modulo = "No definido (no se puede dividir entre 0)"
    
    # 3. Mostrar los resultados de forma clara
print("\n=== RESULTADOS ===")
print(f"La suma de {numero1} + {numero2} es igual a: {suma}")
print(f"La resta de {numero1} - {numero2} es igual a: {resta}")
print(f"La multiplicación de {numero1} x {numero2} es igual a: {multiplicacion}")
print(f"El módulo (residuo de la división) de {numero1} % {numero2} es: {modulo}")
print("==================")42