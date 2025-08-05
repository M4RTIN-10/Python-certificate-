# Instalamos transformers, 
# !pip install -q transformers

from transformers import pipeline
import re

# Cargamos el modelo T5, pequeño pero poderoso
chatbot = pipeline("text2text-generation", model="google/flan-t5-small")

# Diccionario de respuestas predefinidas, tipo el menú de un food truck 
respuestas_predefinidas = {
    # Saludos
    r"hola|saludos|buenas": "¡Qué pasa, crack!  Bienvenido al soporte más cool, ¿cómo te echamos una mano hoy?",
    
    # Envíos
    r"env[ií]o.*tard[eé]|lleg[oó].*tarde": "Uff, parece que tu paquete se fue de rave.  Dame el número de pedido y le damos un check rapidito.",
    r"cu[aá]ndo.*llega|estado.*pedido|d[oó]nde.*mi pedido": "¡Relax, pana! Chequea el estado de tu pedido con el numerito de seguimiento en nuestro portal. ",
    r"c[oó]mo.*hacer.*seguimiento": "Fácil, bro. Usa el link que te mandamos por mail o pásanos el número de orden y te lo stalkeamos. ",

    # Pagos
    r"formas?.*de pago|c[oó]mo.*pagar": "Paga con tarjeta, transferencia, Mercado Pago o PayPal, ¡tú eliges el flow! ",
    r"problema.*pago|fall[oó].*al pagar": "Ay, qué drama con el pago.  Intenta de nuevo o mándanos un screenshot del error, ¡lo arreglamos en un segundo!",
    
    # Devoluciones y reembolsos
    r"devoluci[oó]n|reembolso|quiero devolver": "No hay pex, si quieres devolver algo, pásanos el número de pedido y el porqué, ¡te guiamos con el comeback! ",
    r"cu[aá]nto.*tarda.*reembolso": "El reembolso va en modo express, entre 5-7 días hábiles, dependiendo de tu banco. ¡Paciencia, que llega! ",

    # Productos defectuosos o soporte técnico
    r"producto.*defectuoso|no.*funciona|fall[oó]|dañad[oá]": "Qué mal rollo, pana.  Cuéntanos qué pasó y mándanos el número de pedido, ¡lo resolvemos a la velocidad de la luz! ",
    r"garant[ií]a.*producto|c[oó]mo.*usar.*garant[ií]a": "Todo tiene garantía, ¡tranqui! Pásanos el número de orden y qué le pasa al producto, y lo ponemos en modo solución. ",
    
    # Atención y contacto
    r"horario.*atenci[oó]n": "Estamos on de lunes a viernes, de 9 a 6. ¿Qué rollo quieres resolver ahora? ",
    r"tel[eé]fono.*contacto|c[oó]mo.*comunicarme": "Mándanos un Whats al +52 55 1234 5678 o péganos un DM, ¡tú decides! ",
    
   # Cambios y stock
    r"quiero.*cambiar.*producto|equivocad[oá].*pedido": "Oops, ¿te llegó el pedido wrong? Pásanos el número de orden y qué quieres cambiar, ¡lo hacemos smooth!",
    r"hay.*en stock|disponible.*producto": "Checa el stock en la web o dinos qué buscas, ¡te damos el update al instante! ",

    # Promociones
    r"c[oó]digo.*descuento|promoci[oó]n": "¡Ojo, hay descuentazos! Revisa la página principal o suscríbete para cazar las mejores promos. ",
    
    # Finalización
    r"gracias|muchas gracias|ok|est[aá] bien": "¡De nada, king/queen! Si necesitas más, ya sabes dónde estoy. "
}

# Función para tirar respuestas bien cool
def responder_mensaje(mensaje_usuario):
    for patron, respuesta in respuestas_predefinidas.items():
        if re.search(patron, mensaje_usuario.lower()):
            return respuesta
    # Si no hay match, el modelo T5 entra al quite con un freestyle
    prompt = f"Responde como un agente de atención al cliente bien Gen Z y creativo: {mensaje_usuario}"
    respuesta = chatbot(prompt, max_length=100, do_sample=True)
    return respuesta[0]['generated_text'].strip()

# Función principal, ¡que empiece la party! 
def iniciar_chatbot():
    print(" ¡Bienvenido al chatbot más lit! Escribe 'salir' pa’ cerrar el telón.\n")
    while True:
        mensaje = input("Tú: ")
        if mensaje.lower() == "salir":
            print("Chatbot: ¡Gracias por la vibra, bro! Nos vemos en el próximo live.")
            break
        respuesta = responder_mensaje(mensaje)
        print(f"Chatbot: {respuesta}\n")

# ¡A darle play a esta locura! 
iniciar_chatbot()