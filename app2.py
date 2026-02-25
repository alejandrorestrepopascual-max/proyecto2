import streamlit as st

# 1. EL ARCHIVADOR (Nuestra base de datos de preguntas)
# Cada bloque entre { } es una pregunta distinta. Cada pregunta es un diccionario de 3 entradas (texto, opciones, correcta).
# Creamos la lista de preguntas:
preguntas = [
    {
        "texto": "¿Cuál es el lenguaje de programación que estamos usando?",
        "opciones": ["Java", "Python", "C++", "JavaScript"],
        "correcta": "Python"
    },
    {
        "texto": "¿Qué comando se usa para ejecutar una app de Streamlit?",
        "opciones": ["python run", "streamlit run", "start streamlit"],
        "correcta": "streamlit run"
    },
    {
        "texto": "¿En qué año se lanzó la Web 1.0?",
        "opciones": ["1983", "1990", "2005"],
        "correcta": "1990"
    },
    {   "texto": "¿De que país es Hades66?",
        "opciones": ["Colombia", "Peru", "Puerto rico", "Republica dominicana"],
        "correcta": "Puerto rico"
    },
    {   "texto": "¿Cuantas canciones tiene Hades66?",
        "opciones": ["121", "89", "94", "127"],
        "correcta": "121"
    },
    {
        "texto": "¿Cuantas colaboraciones tiene Hades66?",
        "opciones": ["76", "84", "63", "39"],
        "correcta": "84"
    },
    {   "texto": "¿Cual es la canción más escuchada de Hades66?",
        "opciones": ["PPC", "Ultima cena", "Hablame de dinero", "Emociones"],
        "correcta": "Emociones"
    },
    {   "texto": "¿Cual es mejor cantante?",
        "opciones": ["Melendi", "Myke towers", "Hades66", "Yan block"],
        "correcta": "Hades66"
    },
    {   "texto": "¿Cual es la frase que más dice Hades66?",
        "opciones": ["Mera oye", "la H", "El 66", "Makemoney"],
        "correcta": "El 66"
    },
]
# Configuración visual de la página
st.title("🎓 Mi Primer Examen Interactivo y alomejor el último")
st.write("Responde a las preguntas y pulsa el botoncito al final para saber tu nota.")

# 2. EL FORMULARIO (Agrupamos todo para que no se recargue la web a cada clic)
# Eso se consigue con el comando with

with st.form("quiz_form"):

    # Aquí guardaremos las respuestas que elija el alumno. Será una lista.
    respuestas_usuario = []
   
    # Recorremos el archivador usando un bucle 'for' para crear las preguntas
    for pregunta in preguntas:
        st.subheader(pregunta["texto"]) # Ponemos el texto de la pregunta

        # Creamos los botones de opción (radio)
        eleccion = st.radio("Elige una opción:", pregunta["opciones"], key=pregunta["texto"])

        # Guardamos la elección en nuestra lista usando append ()
        respuestas_usuario.append(eleccion)
        st.write("---") # Una línea para separar preguntas

    # Botón obligatorio para cerrar el formulario
    boton_enviar = st.form_submit_button("Entregar Examen")

# 3. LA CORRECCIÓN (Solo ocurre cuando pulsamos el botón)
if boton_enviar:
    aciertos = 0
    # Total es número de preguntas (usa el método len)
    total = len(preguntas)

    # Comparamos las respuestas del usuario con las 'correctas' del archivador
    for i in range(total):
        if respuestas_usuario[i] == preguntas[i]["correcta"]:
            aciertos = aciertos + 1
    # Calculamos la nota sobre 10
    nota = (aciertos / total) * 10
    nota_redondeada=round(nota,2)

    # Mostramos el resultado con colores
    st.divider()
    st.header(f"Resultado final: {nota_redondeada} / 10")

    if nota >= 5:
        st.success(f"¡Felicidades! Has aprobado con un {nota_redondeada} .")
        st.balloons() # ¡Efecto de globos!
    elif  10<= nota > 5 :
        st.success(f"¡felicidades! has sacado una buena nota con un {nota_redondeada}")
    else:
        st.success(f"Hay que estudiar mas")
        
        
