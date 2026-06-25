
from customtkinter import *
from core import sTry ,setup,engine,Database
from frames import tabview
import ctypes

lang = ctypes.windll.user32.GetKeyboardLayout(0) & 0xFFFF
# print("Persian" if lang == 0x0409 else "English")

# set_appearance_mode('light')

class BlastTool(CTk):
    def __init__(self):
        super().__init__()
        setup.window(self,'BlastTool',500,600,False,True)
        self.db = Database.DataBase(self)
        self.db.createDB()
        self.engine = engine.Engine(self)
        self.tray = sTry.traymanager(self)
        self.tabview = tabview.Tabview(self)


class ErrorApp(CTk):
    def __init__(self):
        super().__init__()
        setup.window(self, 'BlastTool', 350, 150, False, False)
        CTkLabel(self,text='Please change the keyboard language  \n to English and restart app.',
                 font=CTkFont(family="vazir",weight='bold'),
                 text_color="#D87575").pack(pady=15)
        CTkButton(self,
                  text='ok',
                  fg_color="#696969",
                  hover_color="#505050",
                  command=self.destroy).pack(pady=10)


if __name__ == '__main__' and lang == 0x0409:
    BlastTool().mainloop()
else  :
    ErrorApp().mainloop()
