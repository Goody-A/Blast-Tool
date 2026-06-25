import os
from pathlib import Path
import sys



def resource_path(relative_path):
    try:
        base_path = Path(sys._MEIPASS)
    except Exception:
        base_path = Path(__file__).parent

    return base_path / relative_path





class window:
    def __init__(self, app, title='app', width=500, height=500, rx=True, ry=True):
        self.app = app
        self.app.title(title)
        self.app.geometry(f"{width}x{height}")
        self.app.resizable(rx, ry)
        icon_path = resource_path("icon.ico")
        self.app.iconbitmap(str(icon_path))


    
