from django import forms
from django.forms import ModelForm, CharField, ChoiceField, DecimalField, NumberInput, Select, TextInput
from .models import Empleado
from datetime import datetime

class EmpleadoForm(ModelForm):
    nombre = CharField(widget=TextInput(attrs={'class': 'form-control'}))
    cedula = CharField(widget=TextInput(attrs={'class': 'form-control'}))
    direccion = CharField(widget=TextInput(attrs={'class': 'form-control'}))
    sexo = ChoiceField(
        choices=Empleado.SEXO_CHOICES,
        widget=Select(attrs={'class': 'form-control'})
    )
    sueldo = DecimalField(widget=NumberInput(attrs={'class': 'form-control'}))
    departamento = CharField(widget=TextInput(attrs={'class': 'form-control'}))
    cargo = CharField(widget=TextInput(attrs={'class': 'form-control'}))

    class Meta:
        model = Empleado
        fields = ["nombre", "cedula", "direccion", "sexo", "sueldo", "departamento", "cargo"]




class RolPago(forms.Form):
    empleado = forms.ModelChoiceField(
        queryset=Empleado.objects.all(),
        label="Empleado",
        empty_label="Seleccione el empleado",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    aniomes = forms.IntegerField(
        label="Año Mes",
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        initial=int(datetime.now().strftime("%Y%m"))
    )
    bono = forms.DecimalField(
        label="Bono",
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        initial=0
    )
    prestamo = forms.DecimalField(
        label="Préstamo",
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        initial=0
    )

