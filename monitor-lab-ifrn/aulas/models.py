from django.db import models

# Create your models here.
class Aula(models.Model):
    professor = models.CharField(max_length=120)
    disciplina = models.CharField(max_length=120)
    laboratorio = models.CharField(max_length=60)
    data = models.DateField()
    hora_inicio = models.TimeField()
    hora_fim = models.TimeField()
    conteudo = models.TextField()
    criado_em =  models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-data","-hora_inicio"]

    def __str__(self):
        return f"{self.disciplina} - {self.laboratorio} ({self.data})"

class ComandoPrevisto(models.Model):
    aula = models.ForeignKey(Aula, on_delete=models.CASCADE, related_name="comandos")
    comando = models.CharField(max_length=255)
    precisa_instalacao = models.BooleanField(default=False)
    liberado = models.BooleanField(default=False)

    def __str__(self):
        return self.comando
