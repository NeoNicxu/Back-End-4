def extras_reserva(request):
    total_monto = 0
    total_horas = 0
    
    # Solo calculamos si el usuario tiene una sesión activa
    if request.user.is_authenticated:
        if 'reserva' in request.session:
            for key, value in request.session['reserva'].items():
                total_monto += int(value['precio']) * int(value['horas'])
                total_horas += int(value['horas'])
                
    # Retornamos ambas variables globalmente
    return {
        'total_monto_reserva': total_monto,
        'total_horas_reserva': total_horas
    }