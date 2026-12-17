
import smtplib
import ssl
from email.message import EmailMessage
from tkinter import *
from tkinter import messagebox, simpledialog

# ---------------- CONFIGURACION ----------------

AZUL_FONDO = "#0B1B35"
AZUL_PANEL = "#142C4E"
AZUL_BOTON = "#244B78"
AZUL_CLARO = "#DCE8F5"
BLANCO = "#FFFFFF"

DESTINATARIOS = {
    "Destinatario 1": "fjcoronati@gmail.com",
    "Destinatario 2": "olariagamilena9@gmail.com",
    "Destinatario 3": "hanaalfaro3@gmail.com"
}

# ---------------- VENTANA PRINCIPAL ----------------

ventana = Tk()
ventana.title("MENSAJERIA - ENVIO DE CORREOS")
ventana.geometry("550x570")
ventana.resizable(False, False)
ventana.config(bg=AZUL_FONDO)

Label(
    ventana,
    text="MENSAJERIA ELECTRONICA",
    bg=AZUL_FONDO,
    fg=BLANCO,
    font=("Arial", 19, "bold")
).pack(pady=20)

Label(
    ventana,
    text="ENVIO DE CORREOS VIA GMAIL",
    bg=AZUL_FONDO,
    fg=AZUL_CLARO,
    font=("Arial", 11)
).pack(pady=5)

marco = Frame(ventana, bg=AZUL_PANEL, padx=20, pady=15)
marco.pack(padx=25, pady=15, fill="both", expand=True)

def crear_etiqueta(texto, fila):
    Label(
        marco,
        text=texto,
        bg=AZUL_PANEL,
        fg=BLANCO,
        font=("Arial", 10, "bold")
    ).grid(row=fila, column=0, sticky="w", pady=10)

def crear_entrada(fila):
    entrada = Entry(
        marco,
        width=37,
        font=("Arial", 10),
        bg=AZUL_CLARO,
        fg=AZUL_FONDO,
        relief="flat"
    )
    entrada.grid(row=fila, column=1, pady=10, padx=8)
    return entrada

# CORREO REMITENTE

crear_etiqueta("Mi correo:", 0)
remitente = crear_entrada(0)

# DESTINATARIOS

crear_etiqueta("Destinatario:", 1)

seleccion = StringVar()
seleccion.set("Seleccionar destinatario")

menu = OptionMenu(
    marco,
    seleccion,
    *DESTINATARIOS.keys()
)

menu.config(
    bg=AZUL_BOTON,
    fg=BLANCO,
    activebackground=AZUL_CLARO,
    activeforeground=AZUL_FONDO,
    width=25,
    relief="flat"
)
menu.grid(row=1, column=1, pady=10)

crear_etiqueta("Correo destino:", 2)
destinatario = crear_entrada(2)

def seleccionar_destinatario(*args):
    nombre = seleccion.get()

    if nombre in DESTINATARIOS:
        destinatario.delete(0, END)
        destinatario.insert(0, DESTINATARIOS[nombre])

seleccion.trace_add("write", seleccionar_destinatario)

# ASUNTO

crear_etiqueta("Asunto:", 3)
asunto = crear_entrada(3)

# MENSAJE

crear_etiqueta("Mensaje:", 4)

mensaje = Text(
    marco,
    width=37,
    height=9,
    font=("Arial", 10),
    bg=AZUL_CLARO,
    fg=AZUL_FONDO,
    relief="flat"
)
mensaje.grid(row=4, column=1, pady=10, padx=8)

# ---------------- ENVIO DE CORREO ----------------

def enviar_email():

    correo_remitente = remitente.get().strip()
    correo_destino = destinatario.get().strip()
    asunto_email = asunto.get().strip()
    contenido = mensaje.get("1.0", END).strip()

    if not correo_remitente or not correo_destino:
        messagebox.showerror(
            "ERROR",
            "Complete los correos electronicos."
        )
        return

    if "@" not in correo_remitente or "@" not in correo_destino:
        messagebox.showerror(
            "ERROR",
            "Ingrese direcciones de correo validas."
        )
        return

    if not asunto_email or not contenido:
        messagebox.showerror(
            "ERROR",
            "Complete el asunto y el mensaje."
        )
        return

    clave = simpledialog.askstring(
        "Autenticacion Gmail",
        "Ingrese su contraseña de aplicacion:",
        show="*",
        parent=ventana
    )

    if not clave:
        messagebox.showwarning(
            "Aviso",
            "No se ingreso la contraseña."
        )
        return

    email = EmailMessage()
    email["From"] = correo_remitente
    email["To"] = correo_destino
    email["Subject"] = asunto_email
    email.set_content(contenido)

    try:
        contexto = ssl.create_default_context()

        with smtplib.SMTP_SSL(
            "smtp.gmail.com",
            465,
            context=contexto
        ) as smtp:

            smtp.login(correo_remitente, clave)
            smtp.send_message(email)

        messagebox.showinfo(
            "MENSAJERIA",
            "¡Correo enviado correctamente!"
        )

        asunto.delete(0, END)
        mensaje.delete("1.0", END)

    except smtplib.SMTPAuthenticationError:
        messagebox.showerror(
            "ERROR",
            "No se pudo autenticar Gmail. "
            "Verifique su correo y contraseña de aplicacion."
        )

    except Exception as error:
        messagebox.showerror(
            "ERROR DE ENVIO",
            f"No se pudo enviar el correo:\n{error}"
        )

# ---------------- BOTONES ----------------

boton_enviar = Button(
    ventana,
    text="ENVIAR CORREO",
    command=enviar_email,
    bg=AZUL_BOTON,
    fg=BLANCO,
    activebackground=AZUL_CLARO,
    activeforeground=AZUL_FONDO,
    font=("Arial", 12, "bold"),
    width=22,
    height=2,
    relief="flat",
    cursor="hand2"
)
boton_enviar.pack(pady=15)

Label(
    ventana,
    text="SISTEMA DE MENSAJERIA",
    bg=AZUL_FONDO,
    fg=AZUL_CLARO,
    font=("Arial", 8)
).pack(pady=5)

ventana.mainloop()

