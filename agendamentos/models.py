from django.db import models


class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)

    def __str__(self):
        return self.nome


class Pet(models.Model):
    nome = models.CharField(max_length=100)
    especie = models.CharField(max_length=50, help_text="Ex.: cachorro, gato")
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name="pets")

    def __str__(self):
        return f"{self.nome} ({self.cliente.nome})"


class Servico(models.Model):
    nome = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        verbose_name = "Serviço"
        verbose_name_plural = "Serviços"

    def __str__(self):
        return f"{self.nome} - R$ {self.preco}"


class Agendamento(models.Model):
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE)
    servico = models.ForeignKey(Servico, on_delete=models.PROTECT, verbose_name="serviço")
    data_hora = models.DateTimeField("data e hora", unique=True)

    class Meta:
        ordering = ["data_hora"]

    def __str__(self):
        return f"{self.pet.nome} - {self.servico.nome} - {self.data_hora:%d/%m/%Y %H:%M}"
