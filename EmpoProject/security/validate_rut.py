from django.core.exceptions import ValidationError

def normalizar_rut(rut):
    return (
        rut.replace(".", "")
        .replace("-", "")
        .strip()
        .upper()
    )


def validate_rut(rut):

    normalizado = normalizar_rut(rut)

    if (
        len(normalizado) < 2
        or not normalizado[:-1].isascii()
        or not normalizado[:-1].isdigit()
    ):
        raise ValidationError("RUT inválido (módulo 11).")

    cuerpo = normalizado[:-1]
    if not 7 <= len(cuerpo) <= 8:
        raise ValidationError("RUT inválido (módulo 11).")
    dv = normalizado[-1]

    suma = sum(
        int(digito) * (2 + indice % 6)
        for indice, digito in enumerate(reversed(cuerpo))
    )

    resultado = 11 - suma % 11

    if resultado == 11:
        esperado = "0"
    elif resultado == 10:
        esperado = "K"
    else:
        esperado = str(resultado)

    if dv != esperado:
        raise ValidationError("RUT inválido (módulo 11).")