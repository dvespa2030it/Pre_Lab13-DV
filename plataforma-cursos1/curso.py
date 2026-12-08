class Curso:
    def __init__(self, titulo, nivel):
        self.titulo = titulo
        self.nivel = nivel
        self._inscritos = []

    def inscribir(self, nombre_estudiante):
        if not nombre_estudiante or nombre_estudiante.strip() == "":
            print(f"[{self.titulo}] Error: no se puede inscribir un nombre vacío.")
            return False

        nombre_limpio = nombre_estudiante.strip()
        if nombre_limpio in self._inscritos:
            print(f"[{self.titulo}] Error: {nombre_limpio} ya está inscrito.")
            return False

        self._inscritos.append(nombre_limpio)
        print(f"[{self.titulo}] Inscripción exitosa: {nombre_limpio}.")
        return True

    def obtener_inscritos(self):
        return self._inscritos.copy()

    def resumen(self):
        return f"Curso: {self.titulo} | Nivel: {self.nivel} | Inscritos: {len(self._inscritos)}"