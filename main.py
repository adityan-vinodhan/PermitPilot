# ------------------------------------------------------------
# PermitPilot
# Author: Adityan Vinodhan
#
# Main file for the PermitPilot application.
# This file starts the GUI.
# ------------------------------------------------------------

from gui import PermitPilot


def main():
    # Create the application window
    app = PermitPilot()

    # Run the application until it is closed
    app.mainloop()


# Start the program
if __name__ == "__main__":
    main()