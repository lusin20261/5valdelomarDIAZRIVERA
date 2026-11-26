print ("====================================")
print ("          MI CALCULADORA            ")
print ("====================================")

while True :
    print("")
    print("¿Qué operación deseas realizar?")
    print("1) Sumar ")
    print("2) Restar")
    print("3) Dividir")
    print("4) Multiplicar")
    print("5) Salir ")
    print("-------------------------------")

    opción = input ("Elige una opción")

    if opción == "1" :
      num1 = input("Ingresa el primer número : ")
      num1 = input(num1)
      num2 = input("Ingresa el segundo número : ")
      num2 = input(num2)
      print("El resultado de la suma es",num1 + num2)

    elif opción == "2" :
       num1 = input("Ingresa el primer número : ")
       num1 = input(num1)
       num2 = input("Ingresa el segundo número : ")
       num2 = input(num2)
       print("El resultado de la resta es", num1 - num2)

    elif opción == "3" :
       num1 = input("Ingresa el primer número : ")
       num1 = input(num1)
       num2 = input("Ingresa el segunddo número : " )
       num2 = input(num2)
       print("El resultado de la divisi")