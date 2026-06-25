import pystray
from PIL import Image, ImageDraw
import threading
import sys
import os

class traymanager :
    def __init__(self,main):
        self.app = main
        self.tray_icon = None
        # self.app.protocol('WM_DELETE_WINDOW', )
        self.app.bind("<Unmap>",self.minimize_to_tray)
    
    def create_image(self):
        try:
            if getattr(sys, 'frozen', False):
                base_path = sys._MEIPASS
            else:
                base_path = os.path.dirname(os.path.abspath(__file__))
            
            icon_path = os.path.join(base_path, "icon.ico")
            return Image.open(icon_path)
        except:
            image = Image.new('RGB', (64, 64), color=(58, 110, 165))
            draw = ImageDraw.Draw(image)
            draw.ellipse((16, 16, 48, 48), fill='white')
            return image
    
    def minimize_to_tray(self,event=None):
        if self.app.state() != "iconic":
            return
        self.app.withdraw()
        if self.tray_icon is None:
            menu = pystray.Menu(
                pystray.MenuItem("open", self.show_window, default=True),
                pystray.MenuItem("Quit BlastTool", self.quit_app)
            )
            
            self.tray_icon = pystray.Icon(
                "app_name",
                self.create_image(),
                "Blast Tool",
                menu
            )
            
            threading.Thread(target=self.tray_icon.run, daemon=True).start()
    
    def show_window(self, icon=None, item=None):
        self.app.deiconify()
        self.stop_tray()
    
    def quit_app(self, icon=None, item=None):
        self.stop_tray()
        self.app.destroy()
    
    def stop_tray(self):
        if self.tray_icon:
            self.tray_icon.stop()
            self.tray_icon = None