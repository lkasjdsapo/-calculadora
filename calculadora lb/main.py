from calculadoraB import trigonometria 
from calculadoraT import calculadora 
from calculadoraE import especial 

mitrigo= trigonometria() # objeto trigonometria
mical= calculadora() # objeto calculadora
mies= especial() 

opcion= " "
while opcion !="15":
    print("  Menu calculadora    ")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("5. Seno")
    print("6. Coseno")
    print("7. Tangente")
    print("8. Potencia")
    print("9. Raiz cuadrada")
    print("10. Factorial")
    print("11. Fibonacci")
    print("12. IVA")
    print("13. Maximo comun divisior")
    print("14. Minimo comun multiplo")
    print("15. Salida")



    opcion=input("seleccione una opcion: ")

    if opcion in ["1","2","3","4"]:
        num1=float(input("Ingrese el primer numero: "))
        num2=float(input("Ingrese el segundo numero: "))
    elif opcion in ["5","6","7"]:
            num1=float(input("Ingrese el angulo: "))
    elif opcion == "8":
        num1=float(input("Ingrese la base: "))
        num2=float(input("Ingrese el exponente: "))
    elif opcion == "9":
        num1=float(input("Ingrese el numero: "))
    elif opcion == "10":
        num1=int(input("Ingrese el numero: "))
    elif opcion == "11":
        num1=int(input("¿Cuantos numeros desa mostrar?: "))
    elif opcion == "12":
        num1=float(input("Ingrese el precio: "))
        num2=float(input("Ingrese el IVA: "))
    elif opcion in ["13","14"]:
        num1=int(input("Ingrese el primer numero: "))
        num2=int(input("Ingrese el segundo numero: "))

    if opcion=="1":
        resultado = mical.suma(num1, num2)
        print("resultado de la suma: ", resultado)
        continuar = "s"
        while continuar == "s":
            continuar = input("¿Desea seguir sumando con este resultado? (s/n): ")
            if continuar == "s":
                num_nuevo = float(input("Ingrese el numero a sumar: "))
                resultado = mical.suma(resultado, num_nuevo)
                print("resultado de la suma: ", resultado)

    elif opcion=="2":
        resultado = mical.resta(num1, num2)
        print("resultado de la resta: ", resultado)
        continuar = "s"
        while continuar == "s":
            continuar = input("¿Desea seguir sumando con este resultado? (s/n): ")
            if continuar == "s":
                num_nuevo = float(input("Ingrese el numero a restar: "))
                resultado = mical.resta(resultado, num_nuevo)
                print("resultado de la resta: ", resultado)

    elif opcion=="3":
        resultado = mical.multiplicacion(num1, num2)
        print("Resultado de la multiplicacion:", resultado )
        continuar = "s"
        while continuar == "s":
            continuar = input("¿Desea seguir multiplicando con este resultado? (s/n): ")
            if continuar == "s":
                num_nuevo = float(input("Ingrese el numero a multiplicar: "))
                resultado = mical.multiplicacion(resultado, num_nuevo)
                print("resultado de la multiplicacion: ", resultado)

    elif opcion=="4":
        if num2 == 0:
            print("Error: Division por cero no permitida.")

        else:
            resultado = mical.division(num1, num2)
            print("Resultado de la division:", resultado )

    elif opcion =="5":
        resultado = mitrigo.seno(num1)
        print("Resultado del seno:", resultado )

    elif opcion =="6":
        resultado = mitrigo.coseno(num1)
        print("Resultado del coseno:", resultado )

    elif opcion =="7":
        resultado = mitrigo.tangente(num1)
        print("Resultado de la tangente:", resultado )

    elif opcion =="8":
        resultado = mical.potencia(num1, num2)
        print("Resultado de la potencia:", resultado )

    elif opcion =="9":
        resultado = mitrigo.raiz_cuadrada(num1)
        print("Resultado de la raiz: ", resultado)

    elif opcion =="10":
        resultado = mies.factorial(num1)
        print("Resultado del factorial: ",resultado)

    elif opcion=="11":
        resultado = mies.fibonacci(num1)
        print("el resultado de la serie de Fibonacci es:", resultado)

    elif opcion=="12":
        resultado = mies.iva(num1, num2)
        print("el resultado del producto con IVA es:", resultado)

    elif opcion=="13":
        resultado=mitrigo.mcd(num1,num2)
        print("El maximo comun divisor es:" ,resultado)
    
    elif opcion=="14":
        resultado=mitrigo.mcm(num1,num2)
        print("El minimo comun multiplo es: ",resultado)
        
    elif opcion =="15":
        print("Se termino")

    else:
        print("opcion invalida")