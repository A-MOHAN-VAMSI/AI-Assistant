import os
import subprocess


def open_chrome():
    # Use os.startfile for reliability (Windows).
    os.startfile("chrome")


def open_notepad():
    os.startfile("notepad")


def open_calculator():
    os.startfile("calc")

