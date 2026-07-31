import streamlit as st

st.title("🛒 Nuestra Lista de la Compra")

if "productos" not in st.session_state:
    st.session_state.productos = []

nuevo_producto = st.text_input("¿Qué falta en la cocina?")

if st.button("Añadir a la lista"):
    if nuevo_producto:
        st.session_state.productos.append(nuevo_producto)
        st.success(f"¡Añadido: {nuevo_producto}!")
    else:
        st.warning("Escribe algo primero")

st.subheader("Lista actual:")

if len(st.session_state.productos) == 0:
    st.info("La lista está vacía.")
else:
    for producto in st.session_state.productos:
        st.write(f"🔹 {producto}")

    st.divider()

    if st.button("🗑️ Vaciar la lista entera"):
        st.session_state.productos = [] 
        st.rerun()