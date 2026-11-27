"""
Bill & Paycheck Calendar
------------------------
Track bills, paychecks and purchases on a calendar and see, for every upcoming
payday, how much is due before it arrives and how much you'll have left to spend.

Run:  python bill_calendar.py
Needs only Python 3 (tkinter ships with it).

The code lives in the modules/ folder:
    theme.py          colors, fonts, light/dark themes
    logic.py          budgeting math (no windows, no files)
    storage.py        where the data file lives, loading and saving
    widgets.py        small reusable UI pieces
    dialogs.py        add/edit pop-ups and the day view
    calendar_view.py  the month calendar
    sidebar.py        the right-hand panel
    app.py            the main window that ties it together
"""

import tkinter as tk

from modules.app import App


def main():
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
