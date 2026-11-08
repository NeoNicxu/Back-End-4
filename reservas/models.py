from django.db import models
from django.core.validators import MinValueValidator

# 1. Entidad de Contexto / Agrupación
class Disciplina(models.Model):
    nombre = models.CharField(max_length=50, unique=True, verbose_name="Nombre de la Disciplina")
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre
    
    class Meta:
        verbose_name = "Disciplina"
        verbose_name_plural = "Disciplinas"

# 2. Entidad Principal Gestionable
class Cancha(models.Model):
    # Estado o condición con opciones cerradas (choices)
    ESTADOS = [
        ('disponible', 'Disponible'),
        ('reservada', 'Reservada'),
        ('mantenimiento', 'En Mantenimiento'),
        ('suspendida', 'Suspendida'),
    ]

    # Identificación única
    codigo = models.CharField(max_length=20, unique=True, verbose_name="Código Alfanumérico")
    
    # Relación referencial con PROTECT
    disciplina = models.ForeignKey(Disciplina, on_delete=models.PROTECT, verbose_name="Disciplina")
    
    # Atributos descriptivos
    superficie = models.CharField(max_length=100, verbose_name="Tipo de Superficie (Ej: Sintética, Arcilla)")
    
    # Atributos cuantitativos con validación (MinValueValidator para impedir negativos)
    tarifa_bloque = models.IntegerField(
        validators=[MinValueValidator(0)], 
        verbose_name="Tarifa por Bloque Horario"
    )
    
    # Soporte multimedia
    imagen = models.ImageField(upload_to='canchas/', blank=True, null=True, verbose_name="Imagen de la Cancha")
    
    # Estado con choices
    estado = models.CharField(max_length=20, choices=ESTADOS, default='disponible', verbose_name="Estado Operativo")
    
    # Control de vigencia / baja lógica
    vigente = models.BooleanField(default=True, verbose_name="Vigente (Activa)")

    def __str__(self):
        return f"{self.codigo} - {self.disciplina.nombre}"
    
    class Meta:
        verbose_name = "Cancha"
        verbose_name_plural = "Canchas"