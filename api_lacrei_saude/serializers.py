from rest_framework import serializers
from .models import ConsultaMedica, ProfissionaisSaude

class ProfissionaisSaudeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfissionaisSaude
        fields = '__all__'

from rest_framework import serializers
from .models import ProfissionaisSaude, ConsultaMedica


class ProfissaoRelatedField(serializers.RelatedField):

    def to_internal_value(self, data):

        profissao = ' '.join(str(data).split())

        profissionais = list(
            ProfissionaisSaude.objects.filter(
                profissao__iexact=profissao
            )[:2]
        )

        if len(profissionais) == 0:
            raise serializers.ValidationError(
                "Nenhum profissional encontrado com essa profissão."
            )

        if len(profissionais) > 1:
            raise serializers.ValidationError(
                "Existem vários profissionais com essa profissão. "
                "É necessário identificar um profissional específico."
            )

        return profissionais[0]

    def to_representation(self, value):
        return value.profissao


class ConsultaMedicaSerializer(serializers.ModelSerializer):

    data = serializers.DateTimeField(read_only=True)

    profissao = ProfissaoRelatedField(
        source='profissional',
        queryset=ProfissionaisSaude.objects.all()
    )

    class Meta:
        model = ConsultaMedica
        fields = ['id', 'data', 'profissao']