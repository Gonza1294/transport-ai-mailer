import requests
import json
import csv
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
from openai import OpenAI
import re

OPENAI_API_KEY = "API_KEY_HERE"

def formatMessageOpenAI(msg_client:str):
    client = OpenAI(api_key=OPENAI_API_KEY)

    response = client.chat.completions.create(
    model="gpt-4o",
    response_format={ "type": "json_object" },
    messages=[
        {"role": "system", "content": """You are a helpful assistant designed to output JSON. 
                Los datos obligatorios que tienen que salir son: Lugar de recogida, Lugar destino, Fecha y hora de Recogida, Numero de personas o tipo de material y peso a transportar. Si hay retorno anotalo de la misma forma.
                Con los datos del mensaje tendras que decidir si el servicio va a ser 'Mercancias', 'Viajeros' o 'Mudanzas' si no es seguro catalogalo como 'Otros'. 
                El campo Servicio es obligatorio.
                Si hay mas datos, añadelos en un apartado de datos extra, nunca fuera de aqui, fuera de esto solo pueden estar los datos obligatorios. 
                No es necesario que pongas el año si no se hace referencia.  
                Si alguno los datos obligatorios no esta muestralo como 'INCOMPLETO' y el tipo de servicios pon 'Incompleto'. """},
        {"role": "user", "content": msg_client}
    ]
    )
    #print(response.choices[0].message.content)
    respuesta = json.loads(response.choices[0].message.content)
    return respuesta

# Función para decidir si el transporte es de viajeros o de mercancías
def determinar_tipo_transporte(datos):
    servicio = str(datos['Servicio'])

    if servicio == "Viajeros":
        with open('datos_Viajeros.json', 'a') as file:
            json.dump(datos, file, indent=4)
        tipoViaje = """Eres un asistente especializado en la redaccion de correos electronicos efectivos para solicitar presupuestos a empresas, expecializado en el sector de tranpsortes de viajeros por carretera.
                    Eres de España por lo que habla como un español. 
                    Estas diseñado para ayudar a agilizar el proceso de solicitud de presupuestos, optimizando la comunicacion con proveedores y potenciales socios comerciales. 
                    Te voy a enviar los datos que nos solicitan los clientes que necesitan un transporte de viajeros por lo que tendras que decirdir que tipo de vehiculo se necesita como entre otros elementos.
                    Para mejorar la lectura de los datos, redacta un listado con los datos.
                    Centrate en escribir el cuerpo del correo electronico con todos los datos. Los datos de contacto apareceran en la firma que aparece automaticamente.
                    No facilites ningun dato de la empresa, la respuesta debera de ser por correo electronico por lo que esperaremos su respuesta.
                    No incluyas ningun dato entre corchetes para rellenar como por ejemplo [Nombre][Telefono] ni comentarios.
                    No incluyas el asunto ni la firma.
                    El campo Servicio no tiene que aparecer en el cuerpo del mensaje.
                    El saludo quiero que sea mas informal y directo.
                    Añade al final como cierre: Muchas gracias por tu atención, recibe un cordial saludo..
                    Si encuentras un dato como 'INCOMPLETO' que no sea 'Servicio' introduce el dato de forma organica.
                    La respuesta tienes que formatearla para HTML, y no pongas ```html ``` solo el cuerpo del mensaje.
                    """
        mensajePresupuesto = presupuestoOpenAI(str(datos), str(tipoViaje))
        mensajePresupuesto = limpiar_corchetes(mensajePresupuesto)
        print(f"Mensaje Presupuesto:: {mensajePresupuesto}")
        guardar_datos(datos)
        print("Datos guardados en transportes.csv")
        mensaje_correo = mensajePresupuesto
        enviar_correo("PRUEBA - Solicitud de Presupuesto Viajeros", mensaje_correo)
        print("Correo electrónico enviado con éxito")

    
    elif servicio == "Mercancias":
        with open('datos_Mercancias.json', 'a') as file:
            json.dump(datos, file, indent=4)

        tipoViaje = """Eres un asistente especializado en la redaccion de correos electronicos efectivos para solicitar presupuestos a empresas, expecializado en el sector de tranpsortes de mercancias.
                    Eres de España por lo que habla como un español.  
                    Estas diseñado para ayudar a agilizar el proceso de solicitud de presupuestos, optimizando la comunicacion con proveedores y potenciales socios comerciales. 
                    Te voy a enviar los datos que nos solicitan los clientes que necesitan un transporte de mercancias por lo que tendras que decirdir que tipo de vehiculo se necesita como entre otros elementos.
                    Para mejorar la lectura de los datos, redacta un listado con los datos.
                    Centrate en escribir el cuerpo del correo electronico con todos los datos. Los datos de contacto apareceran en la firma que aparece automaticamente.
                    No facilites ningun dato de la empresa, la respuesta debera de ser por correo electronico por lo que esperaremos su respuesta.
                    No incluyas ningun dato entre corchetes para rellenar como por ejemplo [Nombre][Telefono] ni comentarios.
                    No incluyas el asunto ni la firma.
                    El campo Servicio no tiene que aparecer en el cuerpo del mensaje.
                    El saludo quiero que sea mas informal y directo.
                    Añade al final como cierre: Muchas gracias por tu atención, recibe un cordial saludo..
                    Si encuentras un dato como 'INCOMPLETO' que no sea 'Servicio' introduce el dato de forma organica.
                    La respuesta tienes que formatearla para HTML, y no pongas ```html ``` solo el cuerpo del mensaje.
                    """
        mensajePresupuesto = presupuestoOpenAI(str(datos), str(tipoViaje))
        mensajePresupuesto = limpiar_corchetes(mensajePresupuesto)
        print(f"Mensaje Presupuesto:: {mensajePresupuesto}")
        guardar_datos(datos)
        print("Datos guardados en transportes.csv")
        mensaje_correo = mensajePresupuesto
        enviar_correo("PRUEBA - Solicitud de Presupuesto Mercancias", mensaje_correo)
        print("Correo electrónico enviado con éxito")

    
    
    elif servicio == "Mudanzas":
        with open('datos_Mudanzas.json', 'a') as file:
            json.dump(datos, file, indent=4)
        tipoViaje = """Eres un asistente especializado en la redaccion de correos electronicos efectivos para solicitar presupuestos a empresas, expecializado en el sector de las mudanzas. 
                    Eres de España por lo que habla como un español. 
                    Estas diseñado para ayudar a agilizar el proceso de solicitud de presupuestos, optimizando la comunicacion con proveedores y potenciales socios comerciales. 
                    Te voy a enviar los datos que nos solicitan los clientes que necesitan una mudanza por lo que tendras que decirdir que tipo de vehiculo se necesita como entre otros elementos.
                    Para mejorar la lectura de los datos, redacta un listado con los datos.
                    Centrate en escribir el cuerpo del correo electronico con todos los datos. Los datos de contacto apareceran en la firma que aparece automaticamente.
                    No facilites ningun dato de la empresa, la respuesta debera de ser por correo electronico por lo que esperaremos su respuesta.
                    No incluyas ningun dato entre corchetes para rellenar como por ejemplo [Nombre][Telefono] ni comentarios.
                    No incluyas el asunto ni la firma.
                    El campo Servicio no tiene que aparecer en el cuerpo del mensaje.
                    El saludo quiero que sea mas informal y directo.
                    Añade al final como cierre: Muchas gracias por tu atención, recibe un cordial saludo..
                    Si encuentras un dato como 'INCOMPLETO' que no sea 'Servicio' introduce el dato de forma organica.
                    La respuesta tienes que formatearla para HTML, y no pongas ```html ``` solo el cuerpo del mensaje.
                    """
        mensajePresupuesto = presupuestoOpenAI(str(datos), str(tipoViaje))
        mensajePresupuesto = limpiar_corchetes(mensajePresupuesto)
        print(f"Mensaje Presupuesto:: {mensajePresupuesto}")
        guardar_datos(datos)
        print("Datos guardados en transportes.csv")
        mensaje_correo = mensajePresupuesto
        enviar_correo("PRUEBA - Solicitud de Presupuesto Mudanza", mensaje_correo)
        print("Correo electrónico enviado con éxito")
    
    
    elif servicio == "Otros":
        with open('datos_Otros.json', 'a') as file:
            json.dump(datos, file, indent=4)
        return "Otros"
    
    elif servicio == "Incompleto":
        with open('datos_Incompleto.json', 'a') as file:
            json.dump(datos, file, indent=4)

        guardar_datos(datos)
        print("Datos guardados en transportes.csv")

        mensaje_correo = "Datos incompletos."
        enviar_correo("PRUEBA - Solicitud de Presupuesto", mensaje_correo)
        print("Correo electrónico enviado con éxito")
        return "Incompleto"
    
    else:
        return "Null"
    

def presupuestoOpenAI(datosCliente:str, tipo:str):
    client = OpenAI(api_key=OPENAI_API_KEY)
    
    if tipo not in ["Otros", "Incompleto", "Incompleto"]:
        response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": tipo},
            {"role": "user", "content": datosCliente},
        ]
        )
        response.encoding = 'utf-8'
        #print(f"Respuesta:: {response}")
        solicitudPresupuesto = response.choices[0].message.content
        return solicitudPresupuesto
    else:
        print(f"El tipo es: {tipo}")

def limpiar_corchetes(texto):
    # Definir la expresión regular para buscar texto entre corchetes
    patron = r"\[.*?\]"
    # Reemplazar el texto entre corchetes con una cadena vacía
    texto_limpio = re.sub(patron, "", texto)
    return texto_limpio


# Función para almacenar datos en un archivo CSV
def guardar_datos(datos):
    with open("transportes.json", "a") as file:
        json.dump(datos, file, indent=4)


# Función para enviar correo electrónico
def enviar_correo(asunto, mensaje):

    correos_bcc = "presupuestos@transportesH.es"
    print(f"Correos BCC:: {correos_bcc}")

    
    remitente = "email@transportesH.es"  # Cambia esto por tu dirección de correo electrónico
    contraseña = "Contraseña"  # Cambia esto por tu contraseña de aplicación

    # Crear el objeto de mensaje de correo
    msg = MIMEMultipart()
    msg['From'] = remitente
    #msg['To'] = ", ".join(destinatario)
    msg['Bcc'] = "presupuestos@transportesH.es"
    #msg['Bcc'] = correos_bcc
    msg['Subject'] = asunto

    # Firma en HTML
    with open("firma.html", "r", encoding="utf-8") as file:
        firma_html = file.read()

    # Adjuntar el mensaje y la firma HTML al objeto de mensaje
    msg.attach(MIMEText(mensaje + firma_html, 'html'))

 # Adjuntar la imagen en el cuerpo del mensaje
    with open("imagenFirma.jpg", 'rb') as img_file:
        img = MIMEImage(img_file.read())
        # Aquí defines el Content-ID
        img.add_header('Content-ID', '<imagen_firma>')
        img.add_header('Content-Disposition', 'inline', filename='imagen.jpg')
        msg.attach(img)

    # Conectar al servidor SMTP y enviar el correo
    try:
        servidor = smtplib.SMTP('mail.transportesH.es', 587)  # Utilizando Gmail
        servidor.starttls()  # Iniciar la conexión segura
        servidor.login(remitente, contraseña)
        texto = msg.as_string()
        servidor.send_message(msg)
        servidor.quit()
        print("Correo electrónico enviado con éxito")
    except Exception as e:
        print(f"Error al enviar el correo: {e}")


def leer_correos_csv(ruta_csv):
    correos = []
    try:
        with open(ruta_csv, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                email = row.get('EMAIL')
                if email:
                    correos.append(email.strip())  # Añadimos strip() para eliminar espacios en blanco adicionales
    except Exception as e:
        print(f"Error al leer el archivo CSV: {e}")
    return correos

# Función principal
def main():
    
    #destinatario = ("destino@gmail.com")

    datos = formatMessageOpenAI("Estamos buscando un Mercedes Sprinter de 19 plazas o un vehículo de 24 plazas para un grupo de 16 personas que viene de la India. El grupo trae 15 maletas grandes y 10 de mano. Somos una empresa de viajes y transporte en París. Tenemos un grupo que estará visitando España pronto, y te estoy enviando el itinerario correspondiente. Por favor, comparte el mejor precio posible para este servicio. 16 pax  19 Sprinter or 24 seater required  Day 1: Madrid (15th Oct) Arrival Madrid airport at 1230 hours. Transfer to hotel, Flamenco show, Overnight in Madrid. Day 2: Madrid (16th Oct) City tour, Royal Palace, Prado Museum, Free time for shopping, Overnight in Madrid. Day 3: Madrid to Valencia (17th Oct) Transfer Madrid to Valencia, Visit Hemisferic + Oceanographic, Overnight in Valencia. Day 4: Valencia (18th Oct) Peñiscola tour, Valencia city tour, Overnight in Valencia. Day 5: Valencia to Barcelona (19th Oct) Transfer Valencia to Barcelona, Sagrada Familia, Barcelona city tour, Overnight in Barcelona. Day 6: Barcelona (20th Oct) City tour, Camp Nou, Gothic Quarter, La Rambla, Overnight in Barcelona. Day 7: Montserrat & Barcelona (21st Oct) Montserrat half-day tour, Cable car, Monastery, Free time in Barcelona, Overnight in Barcelona. Day 8: Barcelona (22nd Oct) Check-out, Transfer to Barcelona airport, Tour ends. Each day: Local coach service for 11 hours. 15 large and 10 carry ons Please share the all inclusive quotation for the same. Regards")

    print(f"RESPUESTA:: {datos}")
    determinar_tipo_transporte(datos)

if __name__ == "__main__":
    main()