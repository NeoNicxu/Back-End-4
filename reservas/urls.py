from django.urls import path
from . import views

urlpatterns = [
    # Rutas CRUD (Módulo 3)
    path('', views.catalogo_canchas, name='catalogo'),
    path('cancha/nueva/', views.crear_cancha, name='crear_cancha'),
    path('cancha/editar/<int:cancha_id>/', views.editar_cancha, name='editar_cancha'),
    path('cancha/eliminar/<int:cancha_id>/', views.eliminar_cancha, name='eliminar_cancha'),
    
    # Rutas Sesiones (Módulo 4)
    path('reserva/', views.ver_reserva, name='ver_reserva'),
    path('reserva/agregar/<int:cancha_id>/', views.agregar_cancha, name='agregar_cancha'),
    path('reserva/restar/<int:cancha_id>/', views.restar_cancha, name='restar_cancha'),
    path('reserva/eliminar_item/<int:cancha_id>/', views.eliminar_cancha_reserva, name='eliminar_cancha_reserva'),
    path('reserva/limpiar/', views.limpiar_reserva, name='limpiar_reserva'),
    # Rutas API (Módulo 5)
    path('api/canchas/', views.api_canchas_lista, name='api_canchas_lista'),
    path('api/canchas/<int:pk>/', views.api_cancha_detalle, name='api_cancha_detalle'),
    path('api/disciplinas/', views.api_disciplinas_lista, name='api_disciplinas_lista'),
    path('frontend-api/', views.frontend_api, name='frontend_api'),
]