# PermitPilot

**Author:** Adityan Vinodhan
**Version:** 1.0
**Course:** Introduction to Python Programming
**Program:** Robinson Center, University of Washington (Seattle)
**Project Type:** Final Course Project

---

# Overview

PermitPilot is a desktop application built in Python using CustomTkinter.

It helps student drivers keep track of their learner permit driving hours by allowing them to log drives, monitor total and night driving hours, and view their progress toward Washington State's 50-hour learner permit requirement.

This project was created as the final project for the **Introduction to Python Programming** course through the **Robinson Center at the University of Washington (Seattle).**

---

# Project Vision

Although this version was created for a Python class, my long-term goal is to continue developing PermitPilot into a real mobile application that could eventually be released on the **Apple App Store** and **Google Play Store**.

This desktop version serves as the first prototype and demonstrates the basic features and programming concepts learned in the course.

---

# Why I Chose This Project

As someone who is about to begin learning to drive, I wanted to create a program that solves a real problem.

Many student drivers use paper logs to track their driving hours, which can be difficult to organize or easy to lose. PermitPilot provides a simple digital alternative while also giving me experience building a real software project.

---

# Features

- Dashboard showing:
  - Total driving hours
  - Night driving hours
  - Remaining hours
  - Progress bar

- Log a driving session by entering:
  - Date
  - Total hours
  - Night hours
  - Vehicle
  - Notes

- Input validation to prevent invalid entries

- View all saved driving sessions, and edit or delete them.

- Dark Mode and Light Mode

- Automatically saves driving logs to **drives.txt**

---

# Project Structure

```text
PermitPilot/
│
├── main.py
├── gui.py
├── database.py
├── drives.txt
├── README.md
├── PSEUDOCODE.txt
├── requirements.txt
└── .gitignore
```

---

# Programming Concepts Used

This project uses many topics learned in the course, including:

- Variables
- Functions
- Classes
- Lists
- Loops
- If statements
- File handling
- Exception handling (`try` / `except`)
- User input
- GUI programming
- Modular programming

---

# Requirements

- Python 3.14 or newer
- CustomTkinter

Download Python here:

https://www.python.org/downloads/

Install CustomTkinter:

```bash
pip install customtkinter
```

---

# How to Run

1. Clone or download this repository.

```bash
git clone https://github.com/adityan-vinodhan/PermitPilot.git
```

2. Open the project folder.

3. Install CustomTkinter.

```bash
pip install customtkinter
```

4. Run the program by typing this in the terminal.
```bash
python main.py
```

The PermitPilot window will open.

---

# Example

1. Open PermitPilot.
2. Click **Log Drive**.
3. Enter your driving information.
4. Click **Save Drive**.
5. Return to the Dashboard to see your updated progress.
6. Open History to view previous drives.

---

# Challenges

One challenge was designing a graphical user interface that was simple and easy to use.

Another challenge was making sure incorrect user input would not crash the program.

I solved these problems by organizing my code into separate files, testing each feature, and using `try`/`except` statements for input validation.

---

# Testing

Before submitting the project, I tested that:

- The application opens correctly.
- Driving sessions save correctly.
- The dashboard updates automatically.
- History displays saved drives.
- Dark Mode and Light Mode work.
- Invalid input is handled correctly.
- `drives.txt` is created automatically.
- Data is saved after closing and reopening the program.

---

# Future Improvements

Future versions of PermitPilot may include:

- Support for all 50 U.S. states
- Edit and delete driving sessions
- Calendar view
- Multiple driver profiles
- Driver's education tracker
- PDF export
- Charts and statistics
- Cloud backup
- Mobile app for iOS and Android

---

# Repository

GitHub Repository:

https://github.com/adityan-vinodhan/PermitPilot

---

# License

This project was created for educational purposes as the final project for the **Introduction to Python Programming** course through the **Robinson Center at the University of Washington (Seattle).**

---

# Conclusion

PermitPilot demonstrates the programming concepts learned throughout the course, including file handling, functions, classes, input validation, and graphical user interface (GUI) design.

While this version was created for my Python class, it is also the first prototype of a larger project that I hope to continue developing into a full mobile application for the Google Play Store and the Apple App Store.
