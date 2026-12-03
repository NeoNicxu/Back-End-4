class ReservaSession:
    def __init__(self, request):
        self.request = request
        self.session = request.session
        reserva = self.session.get('reserva')
        if not reserva:
            # Inicializa la colección transitoria en sesión si no existe
            reserva = self.session['reserva'] = {}
        self.reserva = reserva

    def agregar(self, cancha):
        id = str(cancha.id)
        if id not in self.reserva.keys():
            self.reserva[id] = {
                'cancha_id': cancha.id,
                'codigo': cancha.codigo,
                'precio': cancha.tarifa_bloque,
                'horas': 1, # Representa los bloques horarios
                'superficie': cancha.superficie
            }
        else:
            self.reserva[id]['horas'] += 1
        self.guardar()

    def restar(self, cancha):
        id = str(cancha.id)
        if id in self.reserva.keys():
            self.reserva[id]['horas'] -= 1
            if self.reserva[id]['horas'] <= 0:
                self.eliminar(cancha)
            self.guardar()

    def eliminar(self, cancha):
        id = str(cancha.id)
        if id in self.reserva:
            del self.reserva[id]
            self.guardar()

    def limpiar(self):
        self.session['reserva'] = {}
        self.session.modified = True

    def guardar(self):
        self.session['reserva'] = self.reserva
        self.session.modified = True
