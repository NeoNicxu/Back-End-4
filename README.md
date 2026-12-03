# Sistema de Gestión de Complejo Deportivo - API RESTful & JWT
Proyecto desarrollado para la Evaluación Sumativa N° 04 de la asignatura Programación Back End (INACAP). Implementa una API RESTful con Django REST Framework, autenticación mediante JSON Web Tokens (JWT), administración personalizada en español con control de permisos por grupos y una interfaz Front End desacoplada que consume los endpoints mediante JavaScript (fetch).

# Tecnologías Utilizadas
Python 3 & Django
Django REST Framework (djangorestframework)
Simple JWT (djangorestframework-simplejwt)
SQLite3
HTML5, Bootstrap 5 y JavaScript (fetch API)

# Complejo Deportivo y Canchas (CanchasPro)

## Ficha de Registro y Aprobación de la Propuesta
* **Nombre de la Organización o Plataforma:** CanchasPro - Complejo Deportivo
* **Modelo de Negocio / Giro:** Complejo Deportivo / Canchas
* **Integrantes del Equipo:** Nicolás Aguayo - Cristóbal Zurita
* **Entidad de Contexto / Agrupación (ORM):** Disciplina (Fútbol, Pádel, Tenis)
* **Entidad Principal Gestionable (ORM):** Cancha
* **Propósito de la Sesión (request.session):** Reserva de Jornada: Selección de bloques horarios e implementos con desglose total.

---

## Instrucciones de Instalación y Ejecución

1. **Clonar el repositorio y entrar a la carpeta:**

       git clone [https://github.com/NeoNicxu/Back-End-4.git]
       cd [Back-End-4]

2. **Crear y activar el entorno virtual:**

       python -m venv .venv
       # Windows: .venv\Scripts\activate
       # Mac/Linux: source .venv/bin/activate

3. **Instalar dependencias:**

       pip install -r requirements.txt

4. **Configurar Variables de Entorno:**
   * Copiar el archivo `.env.example` y renombrarlo a `.env`.
   * Insertar una `SECRET_KEY` válida y definir `DEBUG=True`.

5. **Aplicar migraciones y poblar la base de datos (Comando Personalizado):**

       python manage.py migrate
       python manage.py poblar_datos

6. **Ejecutar el servidor:**

       python manage.py runserver


## Credenciales de Acceso (Pruebas)
Generadas automáticamente por el comando `poblar_datos`:
* **Administrador (Staff):** Usuario: `admin` | Clave: `admin123`
* **Cliente Estándar:** Usuario: `cliente1` | Clave: `cliente123`

---

## Bitácora de Uso de Inteligencia Artificial (Criterio 2.1.4)

A continuación, se documentan 3 casos en los que se utilizó IA como apoyo al desarrollo técnico, arquitectura y seguridad del proyecto:

**Caso 1: Arquitectura ORM y Validaciones**
* **Prompt:** "Actúa como desarrollador experto en Django. Necesito modelar una base de datos para un Complejo Deportivo. Tengo una entidad de contexto 'Disciplina' y una principal 'Cancha'. ¿Cómo estructuro los modelos cumpliendo buenas prácticas, protegiendo las tarifas de valores negativos y asegurando que no se borren disciplinas en uso?"
* **Respuesta Técnica:** La IA generó los modelos utilizando `models.ForeignKey(Disciplina, on_delete=models.PROTECT)` para evitar borrados accidentales en cascada. Además, sugirió la implementación de `MinValueValidator(0)` de `django.core.validators` para blindar el campo numérico de la tarifa.
* **Adaptación Aplicada:** Se integró el código en `reservas/models.py`, agregando además el campo booleano `vigente` para manejar la baja lógica requerida por la rúbrica y las opciones cerradas (`choices`) para el estado operativo de la cancha.

**Caso 2: Seguridad y Protección de Rutas (CRUD)**
* **Prompt:** "Tengo listas mis vistas CRUD en Django para gestionar las canchas, pero actualmente cualquier usuario puede acceder a las URL de creación o eliminación. ¿Cómo protejo estas vistas para que solo el personal autorizado (staff) pueda ejecutar estas acciones?"
* **Respuesta Técnica:** La IA explicó el uso de decoradores de autenticación y autorización en Django, proporcionando ejemplos con `@login_required` y `@user_passes_test`. Sugirió crear una función auxiliar `def es_staff(user): return user.is_staff` para validar el rol.
* **Adaptación Aplicada:** Se importaron e implementaron los decoradores en `views.py` sobre las funciones `crear_cancha`, `editar_cancha` y `eliminar_cancha`, asegurando el Backoffice. También se integró el bloque `{% csrf_token %}` en todos los formularios HTML devueltos por estas vistas.

**Caso 3: Manejo de Sesiones HTTP (request.session) y Context Processor**
* **Prompt:** "Necesito crear un carrito o canasta de reservas temporal usando request.session en Django, donde el usuario acumule bloques de horas por cancha. Además, requiero que el total de horas y el dinero acumulado se vean siempre en el Navbar del sitio, sin importar en qué página esté el usuario."
* **Respuesta Técnica:** La IA propuso dividir la lógica en dos partes: una clase `ReservaSession` orientada a objetos para encapsular los métodos transitorios (`agregar`, `restar`, `limpiar`, `guardar` en memoria), y la creación de un `context_processor.py` para inyectar un diccionario con los totales de forma global.
* **Adaptación Aplicada:** Se creó el archivo `reserva.py` manipulando diccionarios de Python dentro de `request.session`. Se registró exitosamente el Context Processor en `settings.py` (sección TEMPLATES), permitiendo renderizar las variables `total_monto_reserva` y `total_horas_reserva` directamente en `base.html`.