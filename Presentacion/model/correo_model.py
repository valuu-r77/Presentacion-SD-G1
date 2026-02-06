class Correo:
    def __init__(self, destinatario, asunto, mensaje, imagen_path=None):
        self.destinatario = destinatario
        self.asunto = asunto
        self.mensaje = mensaje
        self.imagen_path = imagen_path
