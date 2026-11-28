"""
    The main window: startup, theme switching, responsive layout and auto-posting.
"""

import tkinter as tk
from datetime import date
from tkinter import messagebox, ttk

class App():
    def __init__(self, root):
        # Main window
        self.root = root
        root.title("Bill Calendar")
        root.geometry("1280x800")
        root.minsize(110,720)

        # Get data from expenses json

        # color palettes and theme stuff

        # dates
        today = date.today()
        self.year, self.month = today.year, today.month

        # other
        self.tab = "items"
        self.page = "calendar"
        self.mode = "full"
        self.full_needed = 10 ** 6
        self._cfg_job = None