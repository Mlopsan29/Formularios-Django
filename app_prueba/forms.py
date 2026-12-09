from django import forms
from .models import Registro

class RegistroForm(forms.ModelForm):
    class Meta:
        model = Registro
        fields = ['nombre', 'descripcion', 'categoria', 'puntuacion', 'fecha_inicio', 'fecha_fin', 'completado']
        widgets = {
            'fecha_inicio': forms.DateInput(attrs={'type': 'date'}),
            'fecha_fin': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        inicio = cleaned_data.get('fecha_inicio')
        fin = cleaned_data.get('fecha_fin')

        if inicio and fin and inicio >= fin:
            raise forms.ValidationError("La fecha de inicio debe ser anterior a la fecha de fin.")
        return cleaned_data


class BusquedaRegistroForm(forms.Form):
    texto = forms.CharField(label="Buscar por nombre", required=False)
    fecha_desde = forms.DateField(label="Desde", required=False, widget=forms.DateInput(attrs={'type': 'date'}))
    fecha_hasta = forms.DateField(label="Hasta", required=False, widget=forms.DateInput(attrs={'type': 'date'}))
    no_completados = forms.BooleanField(label="Solo NO completados", required=False)