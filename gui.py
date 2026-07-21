import customtkinter as ctk


# -----------------------------
# Configure Appearance
# -----------------------------
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class PermitPilot(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window
        self.title("PermitPilot")
        self.geometry("1100x700")
        self.minsize(900, 600)

        # ==========================
        # Sidebar
        # ==========================

        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")

        self.logo = ctk.CTkLabel(
            self.sidebar,
            text="🚗 PermitPilot",
            font=("Segoe UI", 24, "bold")
        )
        self.logo.pack(pady=(30, 40))

        self.dashboard_btn = ctk.CTkButton(
            self.sidebar,
            text="Dashboard",
            command=self.show_dashboard
        )
        self.dashboard_btn.pack(padx=20, pady=10, fill="x")

        self.log_btn = ctk.CTkButton(
            self.sidebar,
            text="Log Drive",
            command=self.show_log_drive
        )
        self.log_btn.pack(padx=20, pady=10, fill="x")

        self.history_btn = ctk.CTkButton(
            self.sidebar,
            text="History",
            command=self.show_history
        )
        self.history_btn.pack(padx=20, pady=10, fill="x")

        self.vehicle_btn = ctk.CTkButton(
            self.sidebar,
            text="Vehicles",
            command=self.show_vehicles
        )
        self.vehicle_btn.pack(padx=20, pady=10, fill="x")

        self.settings_btn = ctk.CTkButton(
            self.sidebar,
            text="Settings",
            command=self.show_settings
        )
        self.settings_btn.pack(padx=20, pady=10, fill="x")

        # ==========================
        # Main Content
        # ==========================

        self.content = ctk.CTkFrame(self)
        self.content.pack(side="right", fill="both", expand=True)

        self.page_title = ctk.CTkLabel(
            self.content,
            text="Dashboard",
            font=("Segoe UI", 30, "bold")
        )
        self.page_title.pack(pady=30)

        self.page_text = ctk.CTkLabel(
            self.content,
            text="Welcome to PermitPilot!\n\nTrack your driving progress here.",
            font=("Segoe UI", 18)
        )
        self.page_text.pack()

    # =============================
    # Navigation Functions
    # =============================

    def show_dashboard(self):
        self.page_title.configure(text="Dashboard")
        self.page_text.configure(
            text="Welcome to PermitPilot!\n\nTrack your driving progress."
        )

    def show_log_drive(self):
        self.page_title.configure(text="Log Drive")
        self.page_text.configure(
            text="This page will let you log a driving session."
        )

    def show_history(self):
        self.page_title.configure(text="History")
        self.page_text.configure(
            text="Your previous driving sessions will appear here."
        )

    def show_vehicles(self):
        self.page_title.configure(text="Vehicles")
        self.page_text.configure(
            text="Manage the vehicles you drive."
        )

    def show_settings(self):
        self.page_title.configure(text="Settings")
        self.page_text.configure(
            text="Customize PermitPilot."
        )