
import streamlit as st

st.title("🏠 All Star Tower Defense X")
st.write("Esta es la página de los traits conseguibles en **ASTD X**.")

st.markdown("""
Los atributos son modificadores que otorgan mejoras significativas a tus unidades. Puedes obtenerlos en el robot o usándolos en tu inventario. Cada tirada cuesta... 1 Trait Burner.
""")

st.image('data:image/jpeg;base64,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', caption='Trait Burners')


tab1, tab2, tab3, tab4 = st.tabs(["All Star", "Genesis", "Corrupted", "Bloodlust"])
with tab1:
   st.header("All Star")
   st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRfu808HTmNpXemo_BqN0dknrftEmYejF498dEEqiiU4b-U5USygV8pZKMRCBFI84jSsrA&usqp=CAU") 
   st.markdown("+300% de daño, -10%    de velocidad, +10% RNG. +50% de durabilidad, Límite de unidad 1, Costo total +1,75x, ¡Movimientos de unidad especiales!, (Oculto +200% de dinero en granjas)")

with tab2:
   st.header("Genesis")
   st.image("https://encrypted-tbn1.gstatic.com/images?q=tbn:ANd9GcQ0LIGi-YWmp8xkXfWqeKcmJIC_9JaUK_4t9HwjQcIYjKfMTfz0") 
   st.write("Daño verdadero")

with tab3:
   st.header("Corrupted ")
   st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQBZcCybxxxtYV8g-oTFlTVM-s3WZvqiHIfGfO9ZSLNEPM_Dt8MJzD2kScdfdZ6XxqNMiM&usqp=CAU") 
   st.write("Veneno")

with tab4:
   st.header("Bloodlust")
   st.image("https://procar.ec/wp-content/uploads/2017/01/banner-icon.png") 
   st.write("Sangrado")


# import streamlit as st

# st.header("Página de Inicio")
# st.write("Esta es la sección de inicio de la aplicación.")  

# st.sidebar.title("Menú de Navegación")
# opcion = st.sidebar.radio(
#     "Selecciona una opción:",
#     ("Inicio", "Análisis de Datos", "Configuración", "Ayuda")
# )

# if opcion == "Inicio":
#     st.title("Página de Inicio")
#     st.write("Bienvenido a la aplicación.")
# elif opcion == "Análisis de Datos":
#     st.title("Análisis de Datos")



# menu = ["Inicio", "Calculadora", "Acerca de"]
# choice = st.selectbox("Menú de Navegación", menu)

# if choice == "Inicio":
#     st.title("Página Principal")
# elif choice == "Calculadora":
#     st.title("Calculadora")      

