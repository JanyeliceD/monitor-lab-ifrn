from django import forms
from .models import Aula, ComandoPrevisto


class AulaForm(forms.ModelForm):
    class Meta:
        model = Aula
        fields = [
            "professor",
            "disciplina",
            "laboratorio",
            "data",
            "hora_inicio",
            "hora_fim",
            "conteudo",
        ]
        widgets = {
            "data": forms.DateInput(attrs={"type": "date"}),
            "hora_inicio": forms.TimeInput(attrs={"type": "time"}),
            "hora_fim": forms.TimeInput(attrs={"type": "time"}),
            "conteudo": forms.Textarea(attrs={"rows": 3}),
        }


class ComandoPrevistoForm(forms.ModelForm):
    class Meta:
        model = ComandoPrevisto
        fields = ["comando", "precisa_instalacao"]
