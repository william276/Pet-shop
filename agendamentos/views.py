from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import AgendamentoForm
from .models import Agendamento


def listar_agendamentos(request):
    """Visualizar: busca os agendamentos no banco e mostra na tela."""
    agendamentos = Agendamento.objects.select_related("pet__cliente", "servico")
    return render(request, "agendamentos/lista.html", {"agendamentos": agendamentos})


def criar_agendamento(request):
    """Cadastrar: mostra o formulário e salva se os dados forem válidos."""
    if request.method == "POST":
        form = AgendamentoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Agendamento realizado com sucesso!")
            return redirect("listar_agendamentos")
    else:
        form = AgendamentoForm()
    return render(request, "agendamentos/form.html", {"form": form})
