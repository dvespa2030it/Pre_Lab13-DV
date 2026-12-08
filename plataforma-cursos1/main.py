from tipos_curso import CursoGrabado, CursoEnVivo


# Creación de cursos
curso_python = CursoGrabado("Python desde Cero", "principiante")
curso_poo = CursoEnVivo(
    "Programación Orientada a Objetos",
    "intermedio",
    "Martes y Jueves 18:00",
    "Zoom",
    2
)
curso_git = CursoGrabado("Git y GitHub Básico", "principiante")

# Pruebas en curso grabado
print("--- PRUEBAS CURSO GRABADO ---")
curso_python.inscribir("Ana Pérez")
curso_python.inscribir("Luis Gómez")
curso_python.inscribir("Ana Pérez")  # Intento duplicado
curso_python.inscribir("   ")        # Intento nombre vacío

# Pruebas en curso en vivo
print("\n--- PRUEBAS CURSO EN VIVO ---")
curso_poo.inscribir("María Rodríguez")
curso_poo.inscribir("Carlos Ruiz")
curso_poo.inscribir("Carlos Ruiz")   # Intento duplicado
curso_poo.inscribir("Sofía Méndez")  # Intento que excede el cupo

# Verificación de copia segura en obtener_inscritos()
lista_externa = curso_poo.obtener_inscritos()
lista_externa.append("Estudiante Falso")
print(f"Inscritos reales en {curso_poo.titulo}: {curso_poo.obtener_inscritos()}")

# Polimorfismo: recorrer objetos distintos sin usar if ni isinstance()
print("\n--- RESUMEN DE TODOS LOS CURSOS ---")
cursos = [curso_python, curso_poo, curso_git]
for c in cursos:
    print(c.resumen())

# Filtrado por nivel "principiante"
print("\n--- FILTRADO: NIVEL PRINCIPIANTE ---")
cursos_principiante = []
for c in cursos:
    if c.nivel.lower() == "principiante":
        cursos_principiante.append(c)

print(f"Total de cursos nivel principiante encontrados: {len(cursos_principiante)}")
for c in cursos_principiante:
    print(f"- {c.titulo}")