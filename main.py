import customtkinter as ctk

# =========================
# CONFIGURACIÓN VISUAL
# =========================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# =========================
# VENTANA PRINCIPAL
# =========================

app = ctk.CTk()

app.geometry("1400x800")
app.title("AeroBalance")

# =========================
# FUENTES PERSONALIZADAS
# =========================

title_font = ctk.CTkFont(
    family="Poppins",
    size=42,
    weight="bold"
)

subtitle_font = ctk.CTkFont(
    family="Inter",
    size=16
)

button_font = ctk.CTkFont(
    family="Segoe UI",
    size=15,
    weight="bold"
)

menu_font = ctk.CTkFont(
    family="Poppins",
    size=16,
    weight="bold"
)

# =========================
# SIDEBAR
# =========================

sidebar = ctk.CTkFrame(
    app,
    width=260,
    corner_radius=0,
    fg_color="#0f172a"
)

sidebar.pack(side="left", fill="y")

# =========================
# LOGO
# =========================

logo = ctk.CTkLabel(
    sidebar,
    text="AeroBalance",
    font=("Poppins", 30, "bold"),
    text_color="white"
)

logo.pack(pady=(40, 30))

# =========================
# LÍNEA DECORATIVA
# =========================

line = ctk.CTkFrame(
    sidebar,
    height=2,
    width=180,
    fg_color="#2563eb"
)

line.pack(pady=(0, 30))

# =========================
# BOTONES SIDEBAR
# =========================

dashboard_button = ctk.CTkButton(
    sidebar,
    text="Dashboard",
    width=210,
    height=45,
    font=menu_font,
    fg_color="#1e293b",
    hover_color="#2563eb",
    corner_radius=12
)

dashboard_button.pack(pady=10)

expenses_button = ctk.CTkButton(
    sidebar,
    text="Gastos",
    width=210,
    height=45,
    font=menu_font,
    fg_color="#1e293b",
    hover_color="#2563eb",
    corner_radius=12
)

expenses_button.pack(pady=10)

stats_button = ctk.CTkButton(
    sidebar,
    text="Estadísticas",
    width=210,
    height=45,
    font=menu_font,
    fg_color="#1e293b",
    hover_color="#2563eb",
    corner_radius=12
)

stats_button.pack(pady=10)

# =========================
# ÁREA PRINCIPAL
# =========================

content_frame = ctk.CTkFrame(
    app,
    corner_radius=0,
    fg_color="#111827"
)

content_frame.pack(side="left", fill="both", expand=True)

# =========================
# LOGIN FRAME
# =========================

main_frame = ctk.CTkFrame(
    content_frame,
    width=450,
    height=550,
    corner_radius=25,
    fg_color="#1f2937",
    border_width=1,
    border_color="#374151"
)

main_frame.pack_propagate(False)

main_frame.place(
    relx=0.5,
    rely=0.5,
    anchor="center"
)

# =========================
# TÍTULO
# =========================

title = ctk.CTkLabel(
    main_frame,
    text="Bienvenido",
    font=title_font,
    text_color="white"
)

title.pack(pady=(50, 10))

# =========================
# SUBTÍTULO
# =========================

subtitle = ctk.CTkLabel(
    main_frame,
    text="Inicia sesión para continuar",
    font=subtitle_font,
    text_color="#9ca3af"
)

subtitle.pack(pady=(0, 35))

# =========================
# INPUT USUARIO
# =========================

username_entry = ctk.CTkEntry(
    main_frame,
    placeholder_text="Usuario",
    width=320,
    height=50,
    corner_radius=12,
    border_width=1,
    border_color="#374151",
    fg_color="#111827",
    font=("Inter", 15)
)

username_entry.pack(pady=12)

# =========================
# INPUT CONTRASEÑA
# =========================

password_entry = ctk.CTkEntry(
    main_frame,
    placeholder_text="Contraseña",
    show="•",
    width=320,
    height=50,
    corner_radius=12,
    border_width=1,
    border_color="#374151",
    fg_color="#111827",
    font=("Inter", 15)
)

password_entry.pack(pady=12)

# =========================
# FUNCIÓN LOGIN
# =========================

def login():

    username = username_entry.get()
    password = password_entry.get()

    print("Usuario:", username)
    print("Contraseña:", password)

# =========================
# BOTÓN LOGIN
# =========================

login_button = ctk.CTkButton(
    main_frame,
    text="Iniciar Sesión",
    width=320,
    height=50,
    font=button_font,
    fg_color="#2563eb",
    hover_color="#1d4ed8",
    corner_radius=14,
    command=login
)

login_button.pack(pady=(30, 15))

# =========================
# TEXTO EXTRA
# =========================

extra_text = ctk.CTkLabel(
    main_frame,
    text="AeroBalance v1.0, arriba la maquina",
    font=("Inter", 12),
    text_color="#6b7280"
)

extra_text.pack(side="bottom", pady=20)

# =========================
# EJECUTAR APP
# =========================

app.mainloop()