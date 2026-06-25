from customtkinter import *
from .style import Style
import string

class NameFrame :
    def __init__(self,frame,engine,db):
        self.frame = frame
        self.engine= engine
        self.db = db
        self.totalName = self.db.count_name()
        self.activeName = self.db.count_active_name()
        self.delAllState = 0
        self.style= Style()
        self.header = CTkFrame(self.frame,
                               fg_color="#3a3a3a",
                               height=130)
        
        self.input = CTkEntry(self.header,
                              width=300,
                              border_color=self.style.Color01,
                              font=self.style.font,
                              placeholder_text='Enter name')

        self.btn = CTkButton(self.header,
                             corner_radius=10,
                             fg_color=self.style.Color01, 
                             hover_color=self.style.Color02,
                             text_color=self.style.Color04,
                             font=self.style.font,
                             text='ADD',
                             command=lambda : self.check_input() and self.engine.nameAdd(self))
        
        self.input.bind("<Return>", lambda e:self.check_input() and self.engine.nameAdd(self))
        
        self.btn_del_all = CTkButton(self.header,
                             corner_radius=10,
                             fg_color=self.style.Color01, 
                             hover_color=self.style.Color02,
                             text_color=self.style.Color04,
                             text='DELETE ALL',
                             font=self.style.font,
                             command=lambda : self.engine.nameDelAll(self))
        
        self.btn_active_all = CTkButton(self.header,
                             corner_radius=10,
                             fg_color=self.style.Color01, 
                             hover_color=self.style.Color02,
                             text_color=self.style.Color04,
                             text='ACTIVE ALL',
                             font=self.style.font,
                             command=lambda : (self.db.active_all_name(),self.updateInfo(),self.updatename(),self.engine.update_names()))
        
        self.btn_inactive_all = CTkButton(self.header,
                             corner_radius=10,
                             fg_color=self.style.Color01, 
                             hover_color=self.style.Color02,
                             text_color=self.style.Color04,
                             text=' INACTIVE ALL',
                             font=self.style.font,
                             command=lambda : (self.db.inactive_all_name(),self.updateInfo(),self.updatename(),self.engine.update_names()))
        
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
        
        self.lblTotalName = CTkLabel(self.header,
                                     font=self.style.font,
                                      text=F"Totoal : {self.totalName}")
        
        self.lblActiveName = CTkLabel(self.header,
                                      font=self.style.font,
                                      text=F"Active : {self.activeName}")
        
        self.input.place(x=10,y=10)
        self.btn.place(x=320,y=10)

        self.btn_del_all.place(x=10,y=50)
        self.btn_inactive_all.place(x=165,y=50)
        self.btn_active_all.place(x=320,y=50)

        self.btn_import_name.place(x=165, y=90)
        self.btn_export_name.place(x=320, y=90)

        self.lblTotalName.place(x=13,y=93)
        self.lblActiveName.place(x=89,y=93)


        self.listFrame = CTkScrollableFrame(self.frame)
        self.header.pack(fill="x",padx=1,pady=1,anchor = 'n')
        self.listFrame.pack(fill="both", expand=True,padx=1,pady=1)
        self.updatename()


    def check_input(self):
        self.input.configure(border_color=self.style.Color01)
        if self.input.get().strip() == '':
            self.input.configure(border_color='red')
            return False
        name = [i[1] for i in self.db.load_name()]
        if self.input.get().strip() in name:
            self.input.configure(border_color='red')
            return False
        for i in  self.input.get().strip() :
            if i not in string.ascii_letters + string.digits + string.punctuation + " ":
                self.input.configure(border_color='red')
                return False
        return True
    
    def updatename(self):
        for widget in self.listFrame.winfo_children():
            widget.destroy()
        name = self.db.load_name()
        if not name : return
        for e in name:
            item = CTkFrame(self.listFrame,
                            fg_color='#3a3a3a',
                            height=40,)
            if e[2]:
                CTkLabel(item,text=e[1],text_color=self.style.Color05,font=self.style.font).place(x=10,y=5) 
                CTkButton(item,width=40,text='InA',
                          text_color="#00ff40",
                          fg_color=self.style.Color01, 
                          hover_color=self.style.Color02,
                          command=lambda text = e[1]: (self.db.inactive_name(text),self.updateInfo(),self.updatename(),self.engine.update_names())
                        ).place(x=340,y=5)
            else :
                CTkLabel(item,text=e[1],text_color="#868686").place(x=10,y=5)
                CTkButton(item,width=40,text='Aac',
                          text_color="#000000",
                          fg_color=self.style.Color01, 
                          hover_color=self.style.Color02,
                          command=lambda text = e[1]: (self.db.active_name(text),self.updateInfo(),self.updatename(),self.engine.update_names())
                        ).place(x=340,y=5)
                
            CTkButton(item,width=40,text='❌',
                      text_color="#000000",
                      fg_color=self.style.Color01, 
                      hover_color=self.style.Color02,
                      command=lambda text = e[1] : (self.db.delete_name(text),self.updateInfo(),self.updatename(),self.engine.update_names())
                      ).place(x=390,y=5)
            
            
            item.pack(fill='x',pady = 4)
    def updateInfo(self):
        self.totalName = self.db.count_name()
        self.activeName = self.db.count_active_name()
        self.lblTotalName.configure(text =F"Totoal : {self.totalName}")
        self.lblActiveName.configure(text =F"Active : {self.activeName}")