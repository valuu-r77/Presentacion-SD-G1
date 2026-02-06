import tkinter as tk
from tkinter import filedialog, messagebox
from model.correo_model import Correo
from service.email_service import EmailService


class AppCorreo:

    def __init__(self, root):
        self.root = root
        self.root.title("📧 Envío de Correo Automático")
        self.root.geometry("480x520")
        self.root.configure(bg="#ecf0f1")
        self.root.resizable(False, False)

        self.imagen_path = None

        # CONTENEDOR PRINCIPAL
        card = tk.Frame(root, bg="white")
        card.place(relx=0.5, rely=0.5, anchor="center", width=440, height=480)

        # TÍTULO
        tk.Label(
            card,
            text="📨 Envío de Correo",
            font=("Segoe UI", 18, "bold"),
            bg="white",
            fg="#2c3e50"
        ).pack(pady=(20, 10))

        # DESTINATARIO
        tk.Label(
            card,
            text="Correo Destinatario",
            font=("Segoe UI", 10, "bold"),
            bg="white",
            anchor="w"
        ).pack(fill="x", padx=30)

        self.destinatario_entry = tk.Entry(
            card,
            font=("Segoe UI", 10),
            relief="solid",
            bd=1
        )
        self.destinatario_entry.pack(fill="x", padx=30, pady=5)

        # ASUNTO
        tk.Label(
            card,
            text="Asunto",
            font=("Segoe UI", 10, "bold"),
            bg="white",
            anchor="w"
        ).pack(fill="x", padx=30, pady=(10, 0))

        self.asunto_entry = tk.Entry(
            card,
            font=("Segoe UI", 10),
            relief="solid",
            bd=1
        )
        self.asunto_entry.pack(fill="x", padx=30, pady=5)

        # MENSAJE
        tk.Label(
            card,
            text="Mensaje",
            font=("Segoe UI", 10, "bold"),
            bg="white",
            anchor="w"
        ).pack(fill="x", padx=30, pady=(10, 0))

        self.mensaje_text = tk.Text(
            card,
            font=("Segoe UI", 10),
            height=6,
            relief="solid",
            bd=1
        )
        self.mensaje_text.pack(fill="x", padx=30, pady=5)

        # BOTÓN IMAGEN
        self.btn_imagen = tk.Button(
            card,
            text="📷 Seleccionar Imagen",
            font=("Segoe UI", 10),
            bg="#bdc3c7",
            fg="#2c3e50",
            relief="flat",
            cursor="hand2",
            command=self.seleccionar_imagen
        )
        self.btn_imagen.pack(pady=15)

        # BOTÓN ENVIAR
        self.btn_enviar = tk.Button(
            card,
            text="🚀 Enviar Correo",
            font=("Segoe UI", 11, "bold"),
            bg="#27ae60",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.enviar
        )
        self.btn_enviar.pack(pady=10, ipadx=10, ipady=5)

        # EFECTO HOVER
        self._hover(self.btn_enviar, "#2ecc71", "#27ae60")
        self._hover(self.btn_imagen, "#95a5a6", "#bdc3c7")

    def _hover(self, widget, color_on, color_off):
        widget.bind("<Enter>", lambda e: widget.config(bg=color_on))
        widget.bind("<Leave>", lambda e: widget.config(bg=color_off))

    def seleccionar_imagen(self):
        self.imagen_path = filedialog.askopenfilename(
            filetypes=[("Imágenes", "*.jpg *.png *.jpeg")]
        )

    def enviar(self):
        destinatario = self.destinatario_entry.get().strip()

        if not destinatario:
            messagebox.showwarning(
                "Campo obligatorio",
                "⚠️ Debes ingresar un correo destinatario"
            )
            return

        correo = Correo(
            destinatario=destinatario,
            asunto=self.asunto_entry.get(),
            mensaje=self.mensaje_text.get("1.0", tk.END),
            imagen_path=self.imagen_path
        )

        servicio = EmailService()

        if servicio.enviar_correo(correo):
            messagebox.showinfo("Éxito", "✅ Correo enviado correctamente")
        else:
            messagebox.showerror("Error", "❌ No se pudo enviar el correo")
