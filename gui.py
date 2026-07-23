# PermitPilot - Graphical User Interface (GUI)
# Author: Adityan Vinodhan

import customtkinter as ctk
from database import (
    calculate_night_hours,
    calculate_total_hours,
    load_drives,
    save_all_drives,
    save_drive,
)

# Visual appearance setup
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class PermitPilot(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Window configuration for desktop layout
        self.title("PermitPilot - WA State Edition")
        self.geometry("1020x720")
        self.minsize(940, 660)

        # Typography palette used across pages
        self.fonts = {
            "title": ("Segoe UI", 26, "bold"),
            "subtitle": ("Segoe UI", 18, "bold"),
            "regular": ("Segoe UI", 14),
            "bold": ("Segoe UI", 14, "bold"),
            "stat": ("Segoe UI", 28, "bold"),
            "small": ("Segoe UI", 12),
        }

        # Load initial drive data from file
        self.drives = load_drives()

        # Track navigation buttons for tab highlighting
        self.nav_btns = {}

        # Build main window layout and launch Dashboard
        self.create_sidebar()
        self.create_main_frame()
        self.show_dashboard()

    # ------------------------------------------------------------
    # SIDEBAR NAVIGATION
    # ------------------------------------------------------------
    def create_sidebar(self):
        sidebar = ctk.CTkFrame(self, width=240, corner_radius=0)
        sidebar.pack(side="left", fill="y")

        # Sidebar brand header
        brand_frame = ctk.CTkFrame(sidebar, fg_color="transparent")
        brand_frame.pack(pady=(30, 25), padx=20, fill="x")

        ctk.CTkLabel(brand_frame, text="🚗 PermitPilot", font=("Segoe UI", 24, "bold"), anchor="w").pack(side="top", anchor="w")
        ctk.CTkLabel(brand_frame, text="WA State Permit Tracker", font=self.fonts["small"], text_color="#38BDF8", anchor="w").pack(side="top", anchor="w")

        # Sidebar navigation items
        nav_items = [
            ("dashboard", "📊  Dashboard", self.show_dashboard),
            ("log", "📝  Log Drive", self.show_log_drive),
            ("history", "📜  History", self.show_history),
            ("settings", "⚙️  Settings", self.show_settings),
        ]

        for key, text, command in nav_items:
            btn = ctk.CTkButton(
                sidebar,
                text=text,
                font=self.fonts["bold"],
                height=42,
                anchor="w",
                fg_color="transparent",
                text_color=("gray10", "gray90"),
                hover_color=("gray70", "#1E293B"),
                command=command,
            )
            btn.pack(padx=15, pady=6, fill="x")
            self.nav_btns[key] = btn

    # Highlights the active tab button in the sidebar
    def set_active_nav(self, active_key):
        for key, btn in self.nav_btns.items():
            if key == active_key:
                btn.configure(fg_color="#1F6AA5", text_color="white")
            else:
                btn.configure(fg_color="transparent", text_color=("gray10", "gray90"))

    # ------------------------------------------------------------
    # MAIN DISPLAY CONTAINER
    # ------------------------------------------------------------
    def create_main_frame(self):
        self.main_frame = ctk.CTkFrame(self, corner_radius=15)
        self.main_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)

    # Clears old widgets before rendering a new screen
    def clear_main_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    # ------------------------------------------------------------
    # PAGE 1: DASHBOARD
    # ------------------------------------------------------------
    def show_dashboard(self):
        self.clear_main_frame()
        self.set_active_nav("dashboard")
        self.drives = load_drives()

        # Compute cumulative totals
        total_hours = calculate_total_hours(self.drives)
        night_hours = calculate_night_hours(self.drives)
        remaining_hours = max(0.0, 50.0 - total_hours)

        # Header and footer labels
        ctk.CTkLabel(self.main_frame, text="PermitPilot v1.0 • Washington State Edition", font=self.fonts["small"], text_color="gray").pack(side="bottom", pady=10)
        ctk.CTkLabel(self.main_frame, text="👋 Welcome to PermitPilot", font=self.fonts["title"]).pack(pady=(20, 2))
        ctk.CTkLabel(self.main_frame, text="Track and manage your Washington State learner permit driving hours.", font=self.fonts["regular"], text_color="gray").pack(pady=(0, 15))

        # Dashboard summary cards grid
        cards_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        cards_frame.pack(pady=5, padx=25, fill="x")
        cards_frame.columnconfigure((0, 1), weight=1, uniform="equal")

        card_data = [
            ("⏱️ Total Hours", f"{total_hours:.1f}", "#1F6AA5", 0, 0),
            ("🌙 Night Hours", f"{night_hours:.1f}", "#1F6AA5", 0, 1),
            ("⏳ Remaining", f"{remaining_hours:.1f}", "#E67E22" if remaining_hours > 0 else "#2ECC71", 1, 0),
            ("🎯 WA Goal", "50.0 Hours", "#2ECC71", 1, 1),
        ]
        for title, value, color, row, col in card_data:
            card = ctk.CTkFrame(cards_frame, corner_radius=12)
            card.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")
            ctk.CTkLabel(card, text=title, font=self.fonts["subtitle"]).pack(pady=(12, 2))
            ctk.CTkLabel(card, text=value, font=self.fonts["stat"], text_color=color).pack(pady=(0, 12))

        # Goal progress visualizer
        progress_ratio = min(1.0, total_hours / 50.0)
        percentage = int(progress_ratio * 100)

        progress_card = ctk.CTkFrame(self.main_frame, corner_radius=12)
        progress_card.pack(fill="x", padx=33, pady=12)

        ctk.CTkLabel(progress_card, text=f"🎯 Goal Progress: {percentage}% Completed", font=self.fonts["bold"]).pack(pady=(12, 6))

        progress_bar = ctk.CTkProgressBar(progress_card, width=480, height=16, corner_radius=8)
        progress_bar.set(progress_ratio)
        progress_bar.pack(pady=(0, 6))

        progress_text = f"{total_hours:.1f} of 50.0 total hours logged"
        ctk.CTkLabel(progress_card, text=progress_text, font=self.fonts["regular"], text_color="gray").pack(pady=(0, 12))

        # Display details for the most recently logged drive
        if self.drives:
            latest_drive = self.drives[-1]
            recent_card = ctk.CTkFrame(self.main_frame, corner_radius=10)
            recent_card.pack(fill="x", padx=33, pady=5)

            ctk.CTkLabel(recent_card, text="📍 Most Recent Drive", font=self.fonts["bold"]).pack(pady=(8, 2))

            vehicle_disp = latest_drive[3] if len(latest_drive) > 3 and latest_drive[3] else "Vehicle not specified"
            recent_info = f"📅 {latest_drive[0]}   |   ⏱️ {latest_drive[1]} Hours ({latest_drive[2]} Night)   |   🚘 {vehicle_disp}"
            ctk.CTkLabel(recent_card, text=recent_info, font=self.fonts["regular"], text_color="gray").pack(pady=(0, 8))

    # ------------------------------------------------------------
    # PAGE 2: LOG DRIVE FORM
    # ------------------------------------------------------------
    def show_log_drive(self):
        self.clear_main_frame()
        self.set_active_nav("log")

        center_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        center_frame.pack(expand=True, fill="both", padx=40, pady=10)

        ctk.CTkLabel(center_frame, text="📝 Log a New Drive", font=self.fonts["title"]).pack(pady=(10, 10))

        # Status feedback banner
        self.message_label = ctk.CTkLabel(center_frame, text="", font=self.fonts["bold"])
        self.message_label.pack(pady=(0, 10))

        # Build entry input fields
        self.entries = {}
        fields = [
            ("date", "📅 Date", "MM/DD/YYYY"),
            ("hours", "⏱️ Hours Driven", "Example: 1.5"),
            ("night", "🌙 Night Hours", "Example: 0.5"),
            ("vehicle", "🚘 Vehicle (Optional)", "Example: Subaru Outback"),
            ("notes", "📌 Notes (Optional)", "Practice, highway, parking..."),
        ]

        for key, label_text, placeholder in fields:
            ctk.CTkLabel(center_frame, text=label_text, font=self.fonts["regular"]).pack()
            entry = ctk.CTkEntry(center_frame, width=400, height=36, placeholder_text=placeholder, justify="center")
            entry.pack(pady=(2, 10 if key != "notes" else 15))
            self.entries[key] = entry

        ctk.CTkButton(
            center_frame, text="💾 Save Drive Session", font=self.fonts["bold"],
            height=42, width=240, command=self.save_drive_clicked
        ).pack(pady=5)

    # Displays status feedback text
    def show_message(self, text, color="#FF5555"):
        self.message_label.configure(text=text, text_color=color)

    # Validates user form inputs before saving
    def validate_inputs(self, date, hours_raw, night_raw):
        if not date or not hours_raw or not night_raw:
            return "⚠️ Please fill in all required fields (Date, Hours, Night Hours)."

        try:
            hours = float(hours_raw)
            night_hours = float(night_raw)
        except ValueError:
            return "⚠️ Please enter valid numeric hours."

        if hours <= 0:
            return "⚠️ Hours driven must be greater than zero."
        if night_hours < 0:
            return "⚠️ Night hours cannot be negative."
        if night_hours > hours:
            return "⚠️ Night hours cannot be greater than total hours."

        return None

    # Save button event handler
    def save_drive_clicked(self):
        date = self.entries["date"].get().strip()
        hours_raw = self.entries["hours"].get().strip()
        night_raw = self.entries["night"].get().strip()
        vehicle = self.entries["vehicle"].get().strip()
        notes = self.entries["notes"].get().strip()

        error = self.validate_inputs(date, hours_raw, night_raw)
        if error:
            return self.show_message(error)

        save_drive(date, float(hours_raw), float(night_raw), vehicle, notes)
        self.drives = load_drives()
        self.show_message("✅ Drive Saved Successfully!", color="#2ECC71")
        self.after(1000, self.show_dashboard)

    # ------------------------------------------------------------
    # PAGE 3: HISTORY (WITH EDIT & DELETE)
    # ------------------------------------------------------------
    def show_history(self):
        self.clear_main_frame()
        self.set_active_nav("history")
        ctk.CTkLabel(self.main_frame, text="📜 Drive History", font=self.fonts["title"]).pack(pady=20)

        self.drives = load_drives()
        if not self.drives:
            ctk.CTkLabel(self.main_frame, text="🚫 No driving sessions have been logged yet.", font=self.fonts["regular"], text_color="gray").pack(pady=60)
            return

        scroll_frame = ctk.CTkScrollableFrame(self.main_frame, corner_radius=10)
        scroll_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        # Show drives newest first while keeping track of line indices
        for orig_index in range(len(self.drives) - 1, -1, -1):
            drive = self.drives[orig_index]
            vehicle = drive[3] if len(drive) > 3 and drive[3] else "Not specified"
            notes = drive[4] if len(drive) > 4 and drive[4] else "None"

            card = ctk.CTkFrame(scroll_frame, corner_radius=10)
            card.pack(fill="x", padx=10, pady=8)

            drive_text = (
                f"📅 Date: {drive[0]}\n"
                f"⏱️ Total Hours: {drive[1]}  |  🌙 Night Hours: {drive[2]}\n"
                f"🚘 Vehicle: {vehicle}\n"
                f"📌 Notes: {notes}"
            )

            ctk.CTkLabel(card, text=drive_text, font=self.fonts["regular"], justify="left", anchor="w").pack(side="left", padx=20, pady=12)

            # Edit and Delete buttons on each card
            button_box = ctk.CTkFrame(card, fg_color="transparent")
            button_box.pack(side="right", padx=15, pady=10)

            ctk.CTkButton(
                button_box, text="✏️ Edit", font=self.fonts["bold"], width=80, height=32,
                fg_color="#1F6AA5", command=lambda idx=orig_index: self.open_edit_dialog(idx)
            ).pack(side="top", pady=4)

            ctk.CTkButton(
                button_box, text="🗑️ Delete", font=self.fonts["bold"], width=80, height=32,
                fg_color="#C0392B", hover_color="#922B21", command=lambda idx=orig_index: self.delete_drive(idx)
            ).pack(side="top", pady=4)

    # Deletes a drive entry and updates drives.txt
    def delete_drive(self, index):
        del self.drives[index]
        save_all_drives(self.drives)
        self.show_history()

    # Modal popup box for editing a selected drive
    def open_edit_dialog(self, index):
        drive = self.drives[index]

        edit_window = ctk.CTkToplevel(self)
        edit_window.title("Edit Drive Log")
        edit_window.geometry("450x520")
        edit_window.grab_set()

        ctk.CTkLabel(edit_window, text="✏️ Edit Drive Entry", font=self.fonts["subtitle"]).pack(pady=15)

        err_label = ctk.CTkLabel(edit_window, text="", font=self.fonts["bold"], text_color="#FF5555")
        err_label.pack(pady=(0, 5))

        fields = [
            ("date", "Date", drive[0]),
            ("hours", "Total Hours", drive[1]),
            ("night", "Night Hours", drive[2]),
            ("vehicle", "Vehicle", drive[3] if len(drive) > 3 else ""),
            ("notes", "Notes", drive[4] if len(drive) > 4 else ""),
        ]

        edit_entries = {}
        for key, label_text, value in fields:
            ctk.CTkLabel(edit_window, text=label_text, font=self.fonts["regular"]).pack()
            entry = ctk.CTkEntry(edit_window, width=320, height=34, justify="center")
            entry.insert(0, value)
            entry.pack(pady=(2, 8))
            edit_entries[key] = entry

        def update_clicked():
            date = edit_entries["date"].get().strip()
            hours_raw = edit_entries["hours"].get().strip()
            night_raw = edit_entries["night"].get().strip()
            vehicle = edit_entries["vehicle"].get().strip()
            notes = edit_entries["notes"].get().strip()

            error = self.validate_inputs(date, hours_raw, night_raw)
            if error:
                err_label.configure(text=error)
                return

            self.drives[index] = [date, str(float(hours_raw)), str(float(night_raw)), vehicle, notes]
            save_all_drives(self.drives)
            edit_window.destroy()
            self.show_history()

        ctk.CTkButton(edit_window, text="💾 Save Changes", font=self.fonts["bold"], height=38, width=200, command=update_clicked).pack(pady=15)

    # ------------------------------------------------------------
    # PAGE 4: SETTINGS
    # ------------------------------------------------------------
    def show_settings(self):
        self.clear_main_frame()
        self.set_active_nav("settings")
        ctk.CTkLabel(self.main_frame, text="⚙️ Settings", font=self.fonts["title"]).pack(pady=20)

        # Appearance mode card
        app_frame = ctk.CTkFrame(self.main_frame, corner_radius=12)
        app_frame.pack(padx=40, pady=10, fill="x")

        ctk.CTkLabel(app_frame, text="🎨 Appearance Mode", font=self.fonts["subtitle"]).pack(pady=(15, 10))

        btn_frame = ctk.CTkFrame(app_frame, fg_color="transparent")
        btn_frame.pack(pady=(0, 15))

        ctk.CTkButton(btn_frame, text="🌙 Dark Mode", font=self.fonts["bold"], height=40, width=140, command=lambda: ctk.set_appearance_mode("Dark")).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="☀️ Light Mode", font=self.fonts["bold"], height=40, width=140, command=lambda: ctk.set_appearance_mode("Light")).pack(side="left", padx=10)

        # About section card
        about_frame = ctk.CTkFrame(self.main_frame, corner_radius=12)
        about_frame.pack(padx=40, pady=20, fill="x")

        ctk.CTkLabel(about_frame, text="ℹ️ About PermitPilot", font=self.fonts["subtitle"]).pack(pady=(15, 10))

        about_text = (
            "Version 1.0 (Washington State Edition)\n"
            "Created by Adityan Vinodhan\n\n"
            "Tracks learner permit driving hours for Washington State (50 hours goal).\n"
        )
        ctk.CTkLabel(about_frame, text=about_text, font=self.fonts["regular"], justify="center").pack(pady=(0, 20))
