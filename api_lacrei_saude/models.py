from django.db import models


class ProfissionaisSaude(models.Model):
    nomeSocial = models.CharField(max_length=100, unique=True)
    profissao = models.CharField(max_length=100)
    endereco = models.CharField(max_length=100)
    contato = models.CharField(max_length=13)

    def __str__(self):
        return self.nomeSocial


class ConsultaMedica(models.Model):

    data = models.DateTimeField(auto_now_add=True)

    profissional = models.ForeignKey(
        ProfissionaisSaude, on_delete=models.PROTECT, related_name="consultas"
    )

    def __str__(self):
        return f"Consulta - {self.profissional} - {self.data}"
