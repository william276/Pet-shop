from django import forms
from django.utils import timezone

from .models import Agendamento


class AgendamentoForm(forms.ModelForm):
    """Formulário com as regras de negócio do agendamento."""

    class Meta:
        model = Agendamento
        fields = ["pet", "servico", "data_hora"]
        widgets = {
            "data_hora": forms.DateTimeInput(
                attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["data_hora"].input_formats = ["%Y-%m-%dT%H:%M"]

    def clean_data_hora(self):
        data_hora = self.cleaned_data["data_hora"]

        # Falha 1: horário no passado
        if data_hora < timezone.now():
            raise forms.ValidationError("Não é possível agendar em uma data que já passou.")

        # Falha 2: horário já ocupado
        if Agendamento.objects.filter(data_hora=data_hora).exists():
            raise forms.ValidationError("Este horário já está ocupado. Escolha outro.")

        return data_hora
