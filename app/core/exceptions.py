class AppError(Exception):
    """Exceção base da aplicação."""


class NotFoundError(AppError):
    """Recurso não encontrado."""


class ConflictError(AppError):
    """Conflito de regra de negócio."""


class BadRequestError(AppError):
    """Dados inválidos."""


class UnauthorizedError(AppError):
    """Credenciais inválidas."""


class ForbiddenError(AppError):
    """Acesso negado."""
