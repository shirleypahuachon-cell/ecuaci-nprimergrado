import streamlit as st
import random

st.set_page_config(page_title="Resolver ecuaciones de primer grado", page_icon="➗", layout="centered")

# --------------------- Funciones ---------------------
def generar_ejercicio():
    a = random.choice([i for i in range(-9, 10) if i not in [0, 1, -1]])
    x_sol = random.randint(-20, 20)
    b = random.randint(-20, 20)
    c = a * x_sol + b
    return a, b, c, x_sol


def mostrar_ecuacion(a, b, c):
    ecuacion = ""
    if a == 1:
        ecuacion += "x"
    elif a == -1:
        ecuacion += "-x"
    else:
        ecuacion += f"{a}x"

    if b > 0:
        ecuacion += f" + {b}"
    elif b < 0:
        ecuacion += f" - {abs(b)}"

    ecuacion += f" = {c}"
    return ecuacion


# --------------------- Estado inicial ---------------------
if "a" not in st.session_state:
    st.session_state.a, st.session_state.b, st.session_state.c, st.session_state.sol = generar_ejercicio()
    st.session_state.verificado = False
    st.session_state.correcto = None
    st.session_state.respuesta = None


def nuevo_ejercicio():
    st.session_state.a, st.session_state.b, st.session_state.c, st.session_state.sol = generar_ejercicio()
    st.session_state.verificado = False
    st.session_state.correcto = None
    st.session_state.respuesta = None

# --------------------- Interfaz ---------------------
st.title("Resolución de ecuaciones de primer grado")

st.subheader("Ejercicio")
st.markdown(f"### {mostrar_ecuacion(st.session_state.a, st.session_state.b, st.session_state.c)}")

st.subheader("Tu respuesta")
st.session_state.respuesta = st.number_input("Ingresa el valor de x:", step=1, format="%d")

col1, col2 = st.columns(2)

with col1:
    if st.button("✅ Verificar respuesta"):
        st.session_state.verificado = True
        st.session_state.correcto = (st.session_state.respuesta == st.session_state.sol)

with col2:
    if st.button("🔄 Nuevo ejercicio"):
        nuevo_ejercicio()
        st.rerun()

# Feedback
if st.session_state.verificado:
    if st.session_state.correcto:
        st.success("🎉 ¡Correcto! Has resuelto bien la ecuación.")
    else:
        st.error("❌ Incorrecto. Intenta de nuevo.")
        with st.expander("Ver solución"):
            a, b, c, sol = (
                st.session_state.a,
                st.session_state.b,
                st.session_state.c,
                st.session_state.sol,
            )
            st.write(f"Ecuación: {mostrar_ecuacion(a, b, c)}")
            st.write(f"1) {a}x + {b} = {c}")
            st.write(f"2) {a}x = {c - b}")
            st.write(f"3) x = {(c - b)}/{a}")
            st.write(f"✅ Solución: x = {sol}")

st.caption("Hecho con ❤️ en Streamlit")
