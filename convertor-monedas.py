# Paso 1: Definir el valor actual del Euro y el Dolar

tipo_cambio_eur_a_mxn = 23.79
tipo_cambio_usd_a_mxn = 29.75

# Paso 2: Solicitar al usuario el tipo de conversion

tipo_conversion = input ("Ingrese el tipo de conversion (USD / EUR): ")

# Paso 3: Solicitar al usuario el monto a cnvertir

monto_a_convertir = float (input("Ingrese el monto a convertir: "))

# Paso 4: Realizar la conversion
# Paso 5: Mostrar el resultado al usuario
if tipo_conversion.upper() == "EUR":
 resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
 print("Resultado de conversion a EUR es:", resultado)
elif tipo_conversion.upper() == "USD":
 resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
 print("Resultado de conversion a USD es:", resultado)
else:
 print("No esta dispnoble actualmente el tipo de conversion solicitado")