from security.responder_solicitud import responder_solicitud

def aceptar_solicitud(*, vendedor, solicitud_id):
    return responder_solicitud(
        vendedor=vendedor,
        solicitud_id=solicitud_id,
        aceptar=True,
    )