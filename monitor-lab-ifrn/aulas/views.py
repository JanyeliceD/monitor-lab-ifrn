from django.shortcuts import get_object_or_404, redirect, render
from .forms import AulaForm, ComandoPrevistoForm
from .models import Aula


def lista_aulas(request):
    aulas = Aula.objects.all()
    return render(request, "aulas/lista.html", {"aulas": aulas})


def criar_aula(request):
    if request.method == "POST":
        form = AulaForm(request.POST)
        if form.is_valid():
            aula = form.save()
            return redirect("detalhe_aula", pk=aula.pk)
    else:
        form = AulaForm()
    return render(request, "aulas/form_aula.html", {"form": form})


def detalhe_aula(request, pk):
    aula = get_object_or_404(Aula, pk=pk)
    if request.method == "POST":
        form = ComandoPrevistoForm(request.POST)
        if form.is_valid():
            comando = form.save(commit=False)
            comando.aula = aula
            comando.save()
            return redirect("detalhe_aula", pk=aula.pk)
    else:
        form = ComandoPrevistoForm()
    return render(request, "aulas/detalhe.html", {"aula": aula, "form": form})
