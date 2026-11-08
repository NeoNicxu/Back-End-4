from django import forms
from .models import Cancha

class CanchaForm(forms.ModelForm):
    class Meta:
        model = Cancha
        fields = ['codigo', 'disciplina', 'superficie', 'tarifa_bloque', 'imagen', 'estado', 'vigente']
        # Aplicamos clases de Bootstrap 5 desde el inicio
        widgets = {
            'codigo': forms.TextInput(attrs={'class': 'form-control'}),
            'disciplina': forms.Select(attrs={'class': 'form-select'}),
            'superficie': forms.TextInput(attrs={'class': 'form-control'}),
            'tarifa_bloque': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'vigente': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    # Validación clean_() exigida por la rúbrica
    def clean_tarifa_bloque(self):
        tarifa = self.cleaned_data.get('tarifa_bloque')
        if tarifa < 0:
            raise forms.ValidationError("La tarifa no puede ser negativa.")
        return tarifa