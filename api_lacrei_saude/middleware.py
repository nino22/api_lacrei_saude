import logging
from time import perf_counter

logger = logging.getLogger('api.access')


class ApiAccessLogMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        if not request.path.startswith('/api/'):
            return self.get_response(request)

        inicio = perf_counter()

        try:
            response = self.get_response(request)

        except Exception:
            logger.exception(
                "Erro não tratado: %s %s",
                request.method,
                request.path
            )
            raise

        tempo = (perf_counter() - inicio) * 1000

        mensagem = (
            "%s %s | Status: %s | Tempo: %.2f ms",
            request.method,
            request.path,
            response.status_code,
            tempo
        )

        if response.status_code >= 500:
            logger.error(*mensagem)

        elif response.status_code >= 400:
            logger.warning(*mensagem)

        else:
            logger.info(*mensagem)

        return response