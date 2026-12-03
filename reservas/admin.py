from django.contrib import admin
from .models import Disciplina, Cancha

# 1. Identidad Corporativa (5 puntos de la rúbrica)
admin.site.site_header = 'Complejo Deportivo - Panel de Control'
admin.site.site_title = 'Complejo Deportivo Admin'
admin.site.index_title = 'Gestión Operativa de Recursos y Servicios'

# Registro simple para la entidad de contexto
@admin.register(Disciplina)
class DisciplinaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    search_fields = ('nombre',)

# 2. Configuración Avanzada de ModelAdmin (10 puntos de la rúbrica)
@admin.register(Cancha)
class CanchaAdmin(admin.ModelAdmin):
    # list_display: Identificador, entidad de contexto, valor, estado y vigencia
    list_display = ('codigo', 'disciplina', 'superficie', 'tarifa_bloque', 'estado', 'vigente')
    
    # list_filter: Filtros laterales obligatorios
    list_filter = ('disciplina', 'estado', 'vigente')
    
    # search_fields: Búsqueda textual por identificador y atributos
    search_fields = ('codigo', 'superficie', 'disciplina__nombre')
    
    # list_editable: Edición rápida directa en grilla (número y estado)
    list_editable = ('tarifa_bloque', 'estado', 'vigente')
    
    # fieldsets: Estructura modular del formulario en secciones
    fieldsets = (
        ('Identificación del Recurso', {
            'fields': ('codigo', 'disciplina', 'superficie')
        }),
        ('Gestión Comercial y Operativa', {
            'fields': ('tarifa_bloque', 'estado', 'vigente')
        }),
        ('Recursos Multimedia', {
            'fields': ('imagen',)
        }),
    )

#correcto