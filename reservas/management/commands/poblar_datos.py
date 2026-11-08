from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from reservas.models import Disciplina, Cancha

class Command(BaseCommand):
    help = 'Puebla la base de datos con disciplinas, canchas y usuarios de prueba.'

    def handle(self, *args, **kwargs):
        self.stdout.write("Iniciando la carga de datos...")

        # 1. Crear usuarios de prueba
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@complejo.cl', 'admin123')
            self.stdout.write(self.style.SUCCESS('Usuario superadmin creado (admin / admin123)'))
        
        if not User.objects.filter(username='cliente1').exists():
            User.objects.create_user('cliente1', 'cliente@complejo.cl', 'cliente123')
            self.stdout.write(self.style.SUCCESS('Usuario estándar creado (cliente1 / cliente123)'))

        # 2. Crear 4 Disciplinas (Clasificadores)
        disciplinas_data = ['Fútbol 7', 'Fútbol 11', 'Pádel', 'Tenis']
        disciplinas_creadas = {}
        for nombre in disciplinas_data:
            disciplina, created = Disciplina.objects.get_or_create(nombre=nombre)
            disciplinas_creadas[nombre] = disciplina
        self.stdout.write(self.style.SUCCESS('4 Disciplinas creadas correctamente.'))

        # 3. Crear 8 Canchas (Entidades Principales)
        canchas_data = [
            {'codigo': 'F7-01', 'disciplina': 'Fútbol 7', 'superficie': 'Pasto Sintético', 'tarifa': 25000},
            {'codigo': 'F7-02', 'disciplina': 'Fútbol 7', 'superficie': 'Pasto Sintético', 'tarifa': 25000},
            {'codigo': 'F11-01', 'disciplina': 'Fútbol 11', 'superficie': 'Pasto Natural', 'tarifa': 45000},
            {'codigo': 'F11-02', 'disciplina': 'Fútbol 11', 'superficie': 'Pasto Sintético', 'tarifa': 40000},
            {'codigo': 'PD-01', 'disciplina': 'Pádel', 'superficie': 'Cristal y Césped', 'tarifa': 15000},
            {'codigo': 'PD-02', 'disciplina': 'Pádel', 'superficie': 'Cristal y Césped', 'tarifa': 15000},
            {'codigo': 'TN-01', 'disciplina': 'Tenis', 'superficie': 'Arcilla', 'tarifa': 12000},
            {'codigo': 'TN-02', 'disciplina': 'Tenis', 'superficie': 'Cemento', 'tarifa': 10000},
        ]

        for data in canchas_data:
            Cancha.objects.get_or_create(
                codigo=data['codigo'],
                defaults={
                    'disciplina': disciplinas_creadas[data['disciplina']],
                    'superficie': data['superficie'],
                    'tarifa_bloque': data['tarifa']
                }
            )
        self.stdout.write(self.style.SUCCESS('8 Canchas creadas correctamente.'))
        self.stdout.write(self.style.SUCCESS('¡Proceso de poblado finalizado con éxito!'))