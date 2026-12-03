from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Cancha, Disciplina
from .forms import CanchaForm
from .reserva import ReservaSession

# Verificación de rol para proteger rutas administrativas
def es_staff(user):
    return user.is_staff

# 1. R - READ: Catálogo público
def catalogo_canchas(request):
    # Traemos solo las canchas que están vigentes
    canchas_list = Cancha.objects.filter(vigente=True)
    disciplinas = Disciplina.objects.all()

    # Búsqueda multi-campo con objeto Q (obligatorio en rúbrica)
    query = request.GET.get('q')
    if query:
        canchas_list = canchas_list.filter(
            Q(codigo__icontains=query) |
            Q(superficie__icontains=query) |
            Q(disciplina__nombre__icontains=query)
        )

    # Filtro por entidad de contexto (Disciplina)
    disciplina_id = request.GET.get('disciplina')
    if disciplina_id:
        canchas_list = canchas_list.filter(disciplina_id=disciplina_id)

    # Ordenamiento
    orden = request.GET.get('orden')
    if orden == 'menor_precio':
        canchas_list = canchas_list.order_by('tarifa_bloque')
    elif orden == 'mayor_precio':
        canchas_list = canchas_list.order_by('-tarifa_bloque')

    # Paginación con Paginator (obligatorio en rúbrica)
    paginator = Paginator(canchas_list, 6) # Mostramos 6 canchas por página
    page_number = request.GET.get('page')
    canchas = paginator.get_page(page_number)

    context = {
        'canchas': canchas,
        'disciplinas': disciplinas,
    }
    return render(request, 'reservas/catalogo.html', context)

# 2. C - CREATE: Crear nueva cancha
@login_required
@user_passes_test(es_staff)
def crear_cancha(request):
    if request.method == 'POST':
        # request.FILES es obligatorio para procesar la imagen
        form = CanchaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Cancha creada exitosamente.")
            return redirect('catalogo')
    else:
        form = CanchaForm()
    
    return render(request, 'reservas/form_cancha.html', {'form': form, 'accion': 'Crear'})

# 3. U - UPDATE: Modificar cancha existente
@login_required
@user_passes_test(es_staff)
def editar_cancha(request, cancha_id):
    cancha = get_object_or_404(Cancha, id=cancha_id)
    if request.method == 'POST':
        form = CanchaForm(request.POST, request.FILES, instance=cancha)
        if form.is_valid():
            form.save()
            messages.success(request, "Cancha actualizada exitosamente.")
            return redirect('catalogo')
    else:
        # Formulario precargado con los datos de la cancha
        form = CanchaForm(instance=cancha)
        
    return render(request, 'reservas/form_cancha.html', {'form': form, 'accion': 'Editar'})

# 4. D - DELETE: Baja lógica o eliminación controlada
@login_required
@user_passes_test(es_staff)
def eliminar_cancha(request, cancha_id):
    cancha = get_object_or_404(Cancha, id=cancha_id)
    if request.method == 'POST':
        # Implementamos baja lógica cambiando el estado en lugar de borrar el registro
        cancha.vigente = False
        cancha.save()
        messages.success(request, f"La cancha {cancha.codigo} ha sido dada de baja.")
        return redirect('catalogo')
        
    return render(request, 'reservas/confirmar_eliminar.html', {'cancha': cancha})

# ==========================================
# MÓDULO 4: SESIONES HTTP (RESERVAS)
# ==========================================

@login_required
def agregar_cancha(request, cancha_id):
    reserva = ReservaSession(request)
    cancha = get_object_or_404(Cancha, id=cancha_id)
    
    # Validación de disponibilidad antes de agregar a sesión
    if cancha.estado == 'disponible' and cancha.vigente:
        reserva.agregar(cancha)
        messages.success(request, f"Se agregó un bloque de {cancha.codigo} a tu reserva.")
    else:
        messages.error(request, "Esta cancha no está disponible en este momento.")
    return redirect('catalogo')

@login_required
def restar_cancha(request, cancha_id):
    reserva = ReservaSession(request)
    cancha = get_object_or_404(Cancha, id=cancha_id)
    reserva.restar(cancha)
    return redirect('ver_reserva')

@login_required
def eliminar_cancha_reserva(request, cancha_id):
    reserva = ReservaSession(request)
    cancha = get_object_or_404(Cancha, id=cancha_id)
    reserva.eliminar(cancha)
    return redirect('ver_reserva')

@login_required
def limpiar_reserva(request):
    reserva = ReservaSession(request)
    reserva.limpiar()
    messages.info(request, "La sesión de reserva ha sido vaciada.")
    return redirect('catalogo')

@login_required
def ver_reserva(request):
    # Desglose numérico/económico exigido por la rúbrica
    subtotal = 0
    if 'reserva' in request.session:
        for key, value in request.session['reserva'].items():
            subtotal += int(value['precio']) * int(value['horas'])
    
    # Cálculo de impuestos (IVA 19%) y total final
    iva = int(subtotal * 0.19)
    total_final = subtotal + iva

    context = {
        'subtotal': subtotal,
        'iva': iva,
        'total_final': total_final
    }
    return render(request, 'reservas/reserva.html', context)

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .serializers import CanchaSerializer, DisciplinaSerializer


@api_view(['GET', 'POST'])
# @permission_classes([IsAuthenticated])  # <--- DESCOMENTAR EN LA REVISIÓN EN CLASES
def api_canchas_lista(request):
    if request.method == 'GET':
        canchas = Cancha.objects.all()
        serializer = CanchaSerializer(canchas, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = CanchaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
# @permission_classes([IsAuthenticated])  # <--- DESCOMENTAR EN LA REVISIÓN EN CLASES
def api_cancha_detalle(request, pk):
    try:
        cancha = Cancha.objects.get(pk=pk)
    except Cancha.DoesNotExist:
        return Response({'error': 'Cancha no encontrada'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = CanchaSerializer(cancha)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method in ['PUT', 'PATCH']:
        parcial = (request.method == 'PATCH')
        serializer = CanchaSerializer(cancha, data=request.data, partial=parcial)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        cancha.delete()
        return Response({'mensaje': 'Cancha eliminada correctamente'}, status=status.HTTP_204_NO_CONTENT)


@api_view(['GET'])
def api_disciplinas_lista(request):
    disciplinas = Disciplina.objects.all()
    serializer = DisciplinaSerializer(disciplinas, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


def frontend_api(request):
    return render(request, 'reservas/frontend_api.html')