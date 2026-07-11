import streamlit as st

st.title("formulario de estudiante")


nombre = st.text_input("Nombre del estudiante")

carnet = st.number_input("Carnet del estudiante", min_value=0, max_value=99999999)

edad = st.number_input("Edad del estudiante", min_value=0, max_value=100)

carrera = st.selectbox("Carrera del estudiante", ["Ingeniería", "Medicina", "Derecho", "Arquitectura", "Administración"])

lenguajes = st.multiselect("Lenguajes de programación que conoce", ["Python", "Java", "C++", "JavaScript", "Ruby","PHP"])

nivel = st.slider("Nivel de conocimiento en programación", value=5, min_value=1, max_value=10)

acepto = st.checkbox("Acepto los términos y condiciones")

if st.button("Registrar Datos"):
    if nombre == "" or carnet == 0 or edad == 0 or not acepto:
        st.error("Por favor complete todos los campos y acepte los términos y condiciones.")
    else:
        st.success("Datos registrados correctamente.")

        st.write("Nombre del estudiante:", nombre)
        st.write("Carnet del estudiante:", carnet)
        st.write("Edad del estudiante:", edad)
        st.write("Carrera del estudiante:", carrera)    
        st.write("Lenguajes de programación que conoce:",lenguajes)
        st.write("Nivel de conocimiento en programación:", nivel)