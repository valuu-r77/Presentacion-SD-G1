import smtplib
from email.message import EmailMessage
from config.email_config import SMTP_SERVER, SMTP_PORT, CORREO_REMITENTE, PASSWORD


class EmailService:

    def enviar_correo(self, correo):
        email = EmailMessage()
        email["From"] = CORREO_REMITENTE
        email["To"] = correo.destinatario
        email["Subject"] = correo.asunto
        email.set_content(correo.mensaje)

        # Adjuntar imagen si existe
        if correo.imagen_path:
            with open(correo.imagen_path, "rb") as img:
                img_data = img.read()
                img_name = correo.imagen_path.split("/")[-1]

            email.add_attachment(
                img_data,
                maintype="image",
                subtype="jpeg",
                filename=img_name
            )

        try:
            with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as smtp:
                smtp.login(CORREO_REMITENTE, PASSWORD)
                smtp.send_message(email)

            return True

        except Exception as e:
            print("Error:", e)
            return False
