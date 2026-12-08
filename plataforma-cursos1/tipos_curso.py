from curso import Curso


class CursoGrabado(Curso):
    def resumen(self):
        base = super().resumen()
        return f"{base} | Modalidad: Grabado (se avanza a tu propio ritmo, sin horario fijo)"


class CursoEnVivo(Curso):
    def __init__(self, titulo, nivel, horario, plataforma, cupo_max):
        super().__init__(titulo, nivel)
        self.horario = horario
        self.plataforma = plataforma
        self.cupo_max = cupo_max

    def inscribir(self, nombre_estudiante):
        if len(self._inscritos) >= self.cupo_max:
            print(f"[{self.titulo}] Error: cupo máximo alcanzado ({self.cupo_max} estudiantes).")
            return False
        return super().inscribir(nombre_estudiante)

    def resumen(self):
        base = super().resumen()
        return (
            f"{base} | Modalidad: En vivo | Horario: {self.horario} | "
            f"Plataforma: {self.plataforma} | Cupo: {len(self._inscritos)}/{self.cupo_max}"
        )