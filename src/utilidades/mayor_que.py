def edad_persona(edad):
    if edad >= 18:
        return "Eres mayor de edad"
    else:
        return "Eres menor de edad"

edad = int(input("Ingrese su edad: "))

resultado = edad_persona(edad)

print(resultado)