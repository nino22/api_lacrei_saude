import logging

from django.db import IntegrityError
from django.db.models.deletion import ProtectedError

from rest_framework.decorators import (
    api_view,
    authentication_classes,
    permission_classes
)

from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from rest_framework.response import Response
from rest_framework import status

from .models import ProfissionaisSaude, ConsultaMedica

from .serializers import (
    ProfissionaisSaudeSerializer,
    ConsultaMedicaSerializer
)


logger = logging.getLogger(__name__)


# =====================================================
# A - CADASTRO E LISTAGEM DE PROFISSIONAIS DE SAÚDE
# =====================================================

@api_view(["GET", "POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def cadastrarProfissionaisDeSaude(request):

    try:

        # LISTAR PROFISSIONAIS
        if request.method == "GET":

            profissionais = ProfissionaisSaude.objects.all()

            serializer = ProfissionaisSaudeSerializer(
                profissionais,
                many=True
            )

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        # CADASTRAR PROFISSIONAL
        serializer = ProfissionaisSaudeSerializer(
            data=request.data
        )

        if serializer.is_valid():

            profissional = ProfissionaisSaude.objects.create(
                **serializer.validated_data
            )

            logger.info(
                "Profissional cadastrado. ID: %s",
                profissional.id
            )

            return Response(
                ProfissionaisSaudeSerializer(profissional).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    except IntegrityError:

        logger.exception(
            "Erro de integridade ao cadastrar profissional."
        )

        return Response(
            {"erro": "Já existe um profissional com esse nome social."},
            status=status.HTTP_409_CONFLICT
        )

    except Exception:

        logger.exception(
            "Erro ao cadastrar ou listar profissionais."
        )

        return Response(
            {"erro": "Erro interno no servidor."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


# =====================================================
# B - CONSULTA, EDIÇÃO E EXCLUSÃO DE PROFISSIONAIS
# =====================================================

@api_view(["GET", "PUT", "PATCH", "DELETE"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def editarProfissionaisDeSaude(request, id):

    try:

        profissional = ProfissionaisSaude.objects.filter(
            id=id
        ).first()

        if profissional is None:

            return Response(
                {"erro": "Profissional não encontrado."},
                status=status.HTTP_404_NOT_FOUND
            )

        # CONSULTAR PROFISSIONAL
        if request.method == "GET":

            serializer = ProfissionaisSaudeSerializer(
                profissional
            )

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        # EDITAR PROFISSIONAL
        if request.method in ["PUT", "PATCH"]:

            serializer = ProfissionaisSaudeSerializer(
                profissional,
                data=request.data,
                partial=(request.method == "PATCH")
            )

            if serializer.is_valid():

                profissional = serializer.save()

                logger.info(
                    "Profissional atualizado. ID: %s",
                    id
                )

                return Response(
                    ProfissionaisSaudeSerializer(profissional).data,
                    status=status.HTTP_200_OK
                )

            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        # EXCLUIR PROFISSIONAL
        if request.method == "DELETE":

            profissional.delete()

            logger.info(
                "Profissional excluído. ID: %s",
                id
            )

            return Response(
                status=status.HTTP_204_NO_CONTENT
            )

    except ProtectedError:

        logger.warning(
            "Tentativa de excluir profissional com consultas vinculadas. ID: %s",
            id
        )

        return Response(
            {
                "erro": "Não é possível excluir este profissional, "
                        "pois existem consultas vinculadas."
            },
            status=status.HTTP_409_CONFLICT
        )

    except IntegrityError:

        logger.exception(
            "Erro de integridade ao atualizar profissional."
        )

        return Response(
            {"erro": "Não foi possível atualizar o profissional."},
            status=status.HTTP_409_CONFLICT
        )

    except Exception:

        logger.exception(
            "Erro ao editar ou excluir profissional."
        )

        return Response(
            {"erro": "Erro interno no servidor."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


# =====================================================
# C - CADASTRO, LISTAGEM E BUSCA DE CONSULTAS MÉDICAS
# =====================================================

@api_view(["GET", "POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def cadastrarConsultasMedicas(request):

    try:

        serializer = ConsultaMedicaSerializer(
            data=request.data
        )

        if serializer.is_valid():

            consulta = ConsultaMedica.objects.create(
                **serializer.validated_data
            )

            logger.info(
                "Consulta cadastrada. ID: %s",
                consulta.id
            )

            return Response(
                ConsultaMedicaSerializer(consulta).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    except IntegrityError:

        logger.exception("Erro de integridade ao cadastrar consulta.")

        return Response(
            {"erro": "Erro ao cadastrar consulta."},
            status=status.HTTP_400_BAD_REQUEST
        )

    except Exception:

        logger.exception("Erro ao cadastrar consulta médica.")

        return Response(
            {"erro": "Erro interno no servidor."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

# =====================================================
# D - CONSULTA INDIVIDUAL, EDIÇÃO E EXCLUSÃO DE CONSULTAS
# =====================================================

@api_view(["GET", "PUT", "PATCH", "DELETE"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def editarConsultasMedicas(request, id):

    try:

        consulta = ConsultaMedica.objects.filter(
            id=id
        ).first()

        if consulta is None:

            return Response(
                {"erro": "Consulta não encontrada."},
                status=status.HTTP_404_NOT_FOUND
            )

        # CONSULTAR CONSULTA
        if request.method == "GET":

            serializer = ConsultaMedicaSerializer(
                consulta
            )

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        # EDITAR CONSULTA
        if request.method in ["PUT", "PATCH"]:

            serializer = ConsultaMedicaSerializer(
                consulta,
                data=request.data,
                partial=(request.method == "PATCH")
            )

            if serializer.is_valid():

                consulta = serializer.save()

                logger.info(
                    "Consulta atualizada. ID: %s",
                    id
                )

                return Response(
                    ConsultaMedicaSerializer(consulta).data,
                    status=status.HTTP_200_OK
                )

            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        # EXCLUIR CONSULTA
        if request.method == "DELETE":

            consulta.delete()

            logger.info(
                "Consulta excluída. ID: %s",
                id
            )

            return Response(
                status=status.HTTP_204_NO_CONTENT
            )

    except IntegrityError:

        logger.exception(
            "Erro de integridade ao atualizar consulta."
        )

        return Response(
            {"erro": "Não foi possível atualizar a consulta."},
            status=status.HTTP_409_CONFLICT
        )

    except Exception:

        logger.exception(
            "Erro ao editar ou excluir consulta."
        )

        return Response(
            {"erro": "Erro interno no servidor."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )