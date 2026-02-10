usuario= int(input("ingrese un numero "))
if usuario==1 :
    print("ejercicio 1 suma de tres numeros")
    num1=int(input("ingrese un numero "))
    num2=int(input("ingrese un numero "))
    num3=int(input("ingrese un numero "))
    sum=num1+num2+num3
    print("la suma de los numeros son ", sum )

elif usuario==2:
    print("ejercicio dos suma,resta,multiplicacion")
    num1=int(input("ingrese un numero "))
    num2=int(input("ingrese un numero "))
    sum=num1+num2
    mul=num1*num2
    rest=num1-num2
    div=num1/num2
    print("la suma de los numeros es ",sum)
    print("la resta de los numeros es ",rest)
    print("la multiplicacion de los numeros es ",mul)
    print("la divicion de los numeros es ",div)

elif usuario==3:
    print("nota definitiva")
    n1 = float(input("Nota 1: "))
    n2 = float(input("Nota 2: "))
    n3 = float(input("Nota 3: "))
    definitiva = (n1 + n2 + n3) / 3
    print("Definitiva:", definitiva)

elif usuario==4:
    print("nota definitiva con porcentaje")
    n1 = float(input("Nota 1 (20%): "))
    n2 = float(input("Nota 2 (30%): "))
    n3 = float(input("Nota 3 (50%): "))
    definitiva = (n1 * 0.2) + (n2 * 0.3) + (n3 * 0.5)
    print("Definitiva:", definitiva)


elif usuario == 5:
    print("calcular la velocidad ")
    d = float(input("Distancia en km: "))
    t = float(input("Tiempo en horas: "))
    print("Velocidad:", d / t)


elif usuario== 6:
    print("iva a un prodcuto")
    compra = float(input("Valor de la compra: "))
    descuento = compra * 0.10
    subtotal = compra - descuento
    iva = subtotal * 0.19
    total = subtotal + iva
    print("IVA:", iva)
    print("Total a pagar:", total)


elif usuario == 7:
    print("total de segundos")
    h = int(input("Horas: "))
    m = int(input("Minutos: "))
    s = int(input("Segundos: "))
    total = (h * 3600) + (m * 60) + s
    print("Total en segundos:", total)


elif usuario == 8:
    print("inversion de capita")
    capital = float(input("Capital: "))
    ganancia = capital * 0.02
    print("Ganancia:", ganancia)
    print("Total:", capital + ganancia)


elif usuario == 9:
    print("sueldo en total ")
    sueldo = float(input("Sueldo base: "))
    v1 = float(input("Venta 1: "))
    v2 = float(input("Venta 2: "))
    v3 = float(input("Venta 3: "))
    comision = (v1 + v2 + v3) * 0.10
    print("Comisión:", comision)
    print("Total a recibir:", sueldo + comision)


elif usuario == 10:
    print("descuento a la compra")
    compra = float(input("Total compra: "))
    print("Total a pagar:", compra - (compra * 0.15))


elif usuario == 11:
    print("calificacion final ")
    p1 = float(input("Parcial 1: "))
    p2 = float(input("Parcial 2: "))
    p3 = float(input("Parcial 3: "))
    examen = float(input("Examen final: "))
    trabajo = float(input("Trabajo final: "))
    promedio = (p1 + p2 + p3) / 3
    definitiva = (promedio * 0.55) + (examen * 0.30) + (trabajo * 0.15)
    print("Nota final:", definitiva)


elif usuario == 12:
    print("promedio de hombre y mujer ")
    hombres = int(input("Hombres: "))
    mujeres = int(input("Mujeres: "))
    total = hombres + mujeres
    print("Porcentaje hombres:", (hombres / total) * 100)
    print("Porcentaje mujeres:", (mujeres / total) * 100)


elif usuario == 13:
    print("salario en total ")
    horas = float(input("Horas trabajadas: "))
    valor = float(input("Valor por hora: "))
    print("Salario:", horas * valor)


elif usuario == 14:
    print("factura de una compra ")
    subtotal = 0
    for i in range(4):
        precio = float(input("Precio del articulo: "))
        cantidad = int(input("Cantidad: "))
        subtotal = subtotal + (precio * cantidad)
    iva = subtotal * 0.19
    print("Subtotal:", subtotal)
    print("IVA:", iva)
    print("Total:", subtotal + iva)


elif usuario == 15:
    print("clientes")
    venta = float(input("Monto de la venta: "))
    iva = venta * 0.19
    total = venta + iva
    pago = float(input("Con cuanto paga el cliente: "))
    cambio = pago - total
    print("IVA:", iva)
    print("Total a pagar:", total)
    print("Cambio:", cambio)


elif usuario == 16:
    print("pago total del trabajador")
    total_dia = float(input("Total recaudado en el dia: "))
    pago = total_dia * 0.19
    print("Le corresponde:", pago)


elif usuario == 17:
    print("colilla del pago de empleados")
    salario = float(input("Salario del empleado: "))
    ahorro = float(input("Ahorro mensual: "))
    eps = salario * 0.125
    pension = salario * 0.16
    total = salario - eps - pension - ahorro
    print("Salario:", salario)
    print("Ahorro:", ahorro)
    print("EPS:", eps)
    print("Pension:", pension)
    print("Total a recibir:", total)


elif usuario == 18:
    print("valor a pagar en cuotas por cada estudiante ")
    matricula = float(input("Valor total de la matricula: "))
    print("Primera cuota:", matricula * 0.40)
    print("Segunda cuota:", matricula * 0.25)
    print("Tercera cuota:", matricula * 0.20)
    print("Cuarta cuota:", matricula * 0.15)


elif usuario == 19:
    print("5 notas del un curso de un estudiante")
    nombre = input("Nombre: ")
    programa = input("Programa: ")
    ficha = input("Ficha: ")
    suma = 0
    for i in range(5):
        nota = float(input("Ingrese nota: "))
        suma = suma + nota
    promedio = suma / 5
    print("Nombre:", nombre)
    print("Programa:", programa)
    print("Promedio:", promedio)


elif usuario == 20:
    print("descuento del producto con un 19%")
    precio = float(input("Precio unitario: "))
    cantidad = int(input("Cantidad: "))
    descuento = float(input("Descuento (%): "))
    subtotal = precio * cantidad
    subtotal = subtotal - (subtotal * descuento / 100)
    iva = subtotal * 0.19
    total = subtotal + iva
    print("Subtotal:", subtotal)
    print("IVA:", iva)
    print("Total:", total)


elif usuario == 21:
    print("datos")
    nombre = input("Nombre: ")
    direccion = input("Direccion: ")
    nacimiento = int(input("Año de nacimiento: "))
    edad = 2026 - nacimiento
    print("Nombre:", nombre)
    print("Direccion:", direccion)
    print("Edad:", edad)


elif usuario== 22:
    print("tiempo en llenado del balde ")
    litros = float(input("Tamaño del balde en litros: "))
    tiempo = litros * 1.5
    print("Tiempo en horas:", tiempo)


elif usuario == 23:
    print("tiempo de recorrido a una montaña ")
    metros = float(input("Metros a subir: "))
    tiempo = (5 / 7) * metros
    print("Tiempo en horas:", tiempo)


elif usuario == 24:
    print("gota gota ")
    prestamo = float(input("Monto del prestamo: "))
    interes_anual = prestamo * 0.05
    interes_trimestre = interes_anual / 4
    interes_mes = interes_anual / 12
    total = prestamo + (interes_anual * 5)
    print("Interes en un año:", interes_anual)
    print("Interes tercer trimestre:", interes_trimestre)
    print("Interes primer mes:", interes_mes)
    print("Total en 5 años:", total)