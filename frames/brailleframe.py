from customtkinter import *
from .style import Style
import string

class BrailleFrame :
    def __init__(self,frame,engine,db):
        self.frame = frame
        self.engine= engine
        self.db = db
        self.totalbraille = self.db.count_braille()
        self.delAllState = 0
        self.style= Style()
        self.header = CTkFrame(self.frame,
                               fg_color="#3a3a3a",
                               height=300)
        
        self.input = CTkEntry(self.header,
                              width=300,
                              border_color=self.style.Color01,
                              font=self.style.font,
                              placeholder_text='Enter name')
        self.body = CTkTextbox(self.header,
                               width=300,
                               border_color=self.style.Color01,
                               border_width=2,
                               )

        self.btn = CTkButton(self.header,
                             corner_radius=10,
                             fg_color=self.style.Color01, 
                             hover_color=self.style.Color02,
                             text_color=self.style.Color04,
                             font=self.style.font,
                             text='ADD',
                             command=lambda : self.check_input() and self.engine.brailleAdd(self))
        
        self.input.bind("<Return>", lambda e:self.check_input() and self.engine.brailleAdd(self))
        
        self.btn_del_all = CTkButton(self.header,
                             corner_radius=10,
                             fg_color=self.style.Color01, 
                             hover_color=self.style.Color02,
                             text_color=self.style.Color04,
                             text='DELETE ALL',
                             font=self.style.font,
                             command=lambda : self.engine.nameDelAll(self))
        

    
        self.btn_import_name = CTkButton(self.header,
                             corner_radius=10,
                             fg_color=self.style.Color01, 
                             hover_color=self.style.Color02,
                             text_color=self.style.Color04,
                             text=' IMPORT📥',
                             font=self.style.font,
                             command=lambda : self.engine.import_names(self))
        
        self.btn_export_name = CTkButton(self.header,
                             corner_radius=10,
                             fg_color=self.style.Color01, 
                             hover_color=self.style.Color02,
                             text_color=self.style.Color04,
                             text=' EXPORT📤',
                             font=self.style.font,
                             command=lambda : self.engine.export_names())
        
        self.lblTotalBraille = CTkLabel(self.header,
                                     font=self.style.font,
                                      text=F"Totoal : {self.totalbraille}")
        
    
        
        self.input.place(x=10,y=10)
        self.body.place(x=10,y=50)
        self.btn.place(x=320,y=10)

        # self.btn_del_all.place(x=10,y=50)


        # self.btn_import_name.place(x=165, y=90)
        # self.btn_export_name.place(x=320, y=90)

        self.lblTotalBraille.place(x=13,y=253)
        



        self.listFrame = CTkScrollableFrame(self.frame)
        self.header.pack(fill="x",padx=1,pady=1,anchor = 'n')
        self.listFrame.pack(fill="both", expand=True,padx=1,pady=1)
        self.updatebraille()


    def check_input(self):
        self.input.configure(border_color=self.style.Color01)
        self.body.configure(border_color=self.style.Color01)
        if self.input.get().strip() == '':
            self.input.configure(border_color='red')
            return False
        if self.body.get('1.0','end').strip() == '':
            self.body.configure(border_color='red')
            return False
        braille = [i[1] for i in self.db.load_braille()]
        if self.input.get().strip() in braille:
            self.input.configure(border_color='red')
            return False
        for i in  self.input.get().strip() :
            if i not in string.ascii_letters + string.digits + string.punctuation + " ":
                self.input.configure(border_color='red')
                return False

        return True
    
    def updatebraille(self):
        for widget in self.listFrame.winfo_children():
            widget.destroy()
        braille = self.db.load_braille()
        if not braille : return
        for e in braille:
            item = CTkFrame(self.listFrame,
                            fg_color='#3a3a3a',
                            height=40,)
            CTkLabel(item,text=e[1],text_color=self.style.Color05,font=self.style.font).place(x=10,y=5) 
            CTkButton(item,width=40,text='❌',
                      text_color="#000000",
                      fg_color=self.style.Color01, 
                      hover_color=self.style.Color02,
                      command=lambda text = e[1] : (self.db.delete_braille(text),self.updateInfo(),self.updatebraille(),self.engine.update_braille())
                      ).place(x=390,y=5)
            
            item.pack(fill='x',pady = 4)
    def updateInfo(self):
        self.totalBraille = self.db.count_braille()
        self.lblTotalBraille.configure(text =F"Totoal : {self.totalBraille}")