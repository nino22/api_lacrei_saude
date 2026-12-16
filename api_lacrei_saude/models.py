from django.db import models

# Create your models here.
class pessoasProfissionaisSaude(models.Model):
    nomeSocial = models.CharField(max_length=100, unique=True)
    profissao = models.CharField(max_length=100)
    endereco = models.CharField(max_length=100)
    contato = models.IntegerField(max_length=13)

    def __str__(self):
        return self.nomeSocial

class ConsultaMedica(models.Model):
    data = models.DateTimeField()
    profissional = models.ForeignKey(
        pessoasProfissionaisSaude,
        on_delete=models.PROTECT,
        related_name='consultas'
    )

    def __str__(self):
        return f"Consulta - {self.profissional} - {self.data}"