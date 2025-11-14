#AQUI DEFINIMOS LA ESTRUCUTA QUE NOS TIENE QUE DEVOLVER NUESTRO LLM

from pydantic import BaseModel, Field

class AnalisisCV(BaseModel):
    """MODELO DE DATOS PARA EL ANALISIS COMPLETO DE UN CV."""

    nombre_candidato: str = Field(description="Nombre completo del candidato extraido del CV")
    experiencia_años: str = Field(description="Años totales de experiencia laboral relevante para el puesto.")
    habilidades_clave: list[str] = Field(description="Lista de las 5-7 habilidades del candidato más relevantes para el puesto.")
    education: str = Field(description="Nivel educativo más alto y especialización principal del candidato")
    experiencia_relevante: str = Field(description="Resumen conciso de la experiencia más relevante del candidato")
    fortalezas: list[str] = Field(description="Listado de las 3-5 principales fortalezas del candidato basadas en su perfil")
    areas_mejora: list[str] = Field(description="2-4 áreas dodnde el candidato podría desarrollar o mejorar")
    porcentaje_ajuste: int = Field(description="Porcentaje de ajuste al puesto de 0 a 100 basado en la experiencia, en las habilidades y la formación", ge=0, le=100)