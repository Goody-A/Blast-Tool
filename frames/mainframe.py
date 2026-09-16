from customtkinter import *
from core.config import Config
from .style import Style
import string

class MainFrame :
    def __init__(self,frame,engine,db):
        self.frame = frame
        self.db = db
        self.style = Style()
        self.font =CTkFont(family="vazir",weight='normal')
        self.types = db.load_chatTypes()
        self.titles = [row[1] for row in self.types]
        self.btn = CTkSegmentedButton(  frame,
                                        values=self.titles+["+"],
                                        fg_color='#1A1A1A',
                                        selected_color=self.style.Color01,
                                        selected_hover_color= self.style.Color02,
                                        height=40,
                                        corner_radius=50,
                                        font=self.font,
                                        command= lambda e : engine.chatType(e,self) )
        self.btn.place(x=10,y=20)
        self.btn.set("normal")
        self.input_chatType = CTkEntry( frame,
                                        placeholder_text='Title',
                                        height=30,corner_radius=10)
        
        self.input_key = CTkEntry(      frame, 
                                        placeholder_text='Key',
                                        width=50 ,
                                        height=30,
                                        corner_radius=10)
        
        self.add_chatType = CTkButton(  frame,
                                        text='Add' ,
                                        width=10,
                                        height=30,
                                        corner_radius=10,
                                        fg_color=self.style.Color01,
                                        hover_color=self.style.Color02
                                        )
        
        self.del_chatType = CTkButton(  frame,
                                        text='Del',
                                        width=100, 
                                        height=30,
                                        corner_radius=10,
                                        fg_color=self.style.Color01,
                                        hover_color=self.style.Color02,
                                        command=lambda : engine.chatTypeDel(self))

        self.lbl_del = CTkLabel(frame, text='Are you sure ?', text_color="#C9C9C9")

        self.cancel_del_btn = CTkButton(frame,
                                        text='No',
                                        width=40,
                                        height=30,
                                        corner_radius=10,
                                        fg_color=self.style.Color01,
                                        hover_color=self.style.Color02
                                        )

        self.confirm_del_btn = CTkButton(frame,
                                         text='Yes',
                                         width=40,
                                         height=30,
                                        corner_radius=10,
                                        fg_color=self.style.Color01,
                                        hover_color=self.style.Color02
                                        )


        self.moode_btn = CTkSegmentedButton(  frame,
                                        values=['word','hack','math','clock','braille'],
                                        fg_color='#1A1A1A',
                                        selected_color=self.style.Color01,
                                        selected_hover_color= self.style.Color02,
                                        height=40,
                                        corner_radius=50,
                                        command= lambda e :(  engine.change_mood(self,e) , self.config.chatmood(e)),
                                         )
        self.moode_btn.place(x=10,y=130) 
        # self.moode_btn.set('word')




# ------------------------------------------hack  frame ---------------------


        self.hackFrame = CTkFrame(self.frame,
                                  width=450,
                                 fg_color="#3D3D3D",)

        self.range_hack_lbl = CTkLabel(self.hackFrame,
                text='Start 0 To ',
                )
        self.range_hack_lbl.place(x=10,y=10)
        self.range_hack_input = CTkEntry(self.hackFrame,
                 placeholder_text='100',
                 width=80,
                 height=30,
                 corner_radius=10
                )
        self.range_hack_reset = CTkButton(self.hackFrame,
                                            width=50,
                                            fg_color=self.style.Color01,
                                            hover_color=self.style.Color02,
                                            text='Reset')
        self.range_hack_reset.place(x=210, y=10)

        CTkLabel(self.hackFrame,
                text='Display Format : ',
                ).place(x=10,y=50)
        self.hack_format_input = CTkComboBox(self.hackFrame,
                values=["None","100","100%","100/100"],
                width=100,
                height=30,
                corner_radius=10,
                state='readonly',
                command=lambda e : self.config.DPformat(e))
        
        CTkLabel(self.hackFrame,
                text='Progsses Format : ',
                ).place(x=10,y=90)
        self.hack_progsses_format_input = CTkComboBox(self.hackFrame,
                values=["None","=-","#-","#=","/=","+-","10"],
                width=100,
                height=30,
                corner_radius=10,
                state='readonly',
                command=lambda e : self.config.PRformat(e))
        
        CTkLabel(self.hackFrame,
                text='Text Format : ',
                ).place(x=10,y=130)
        self.hack_text_format_input = CTkEntry(self.hackFrame,
                width=200,
                height=30,
                corner_radius=10)
        
        self.hack_text_format_input.bind(
            "<KeyRelease>",
            lambda event: self.config.textformat(
                self.hack_text_format_input.get()
            )
        )
# ------------------------------------------math  frame ---------------------


        self.mathFrame = CTkFrame(self.frame,
                                  width=450,
                                 fg_color="#3D3D3D",)

        self.range_math_lbl = CTkLabel(self.mathFrame,
                text='Range Number :',
                )
        self.range_math_lbl.place(x=10,y=10)
        self.range_math_input = CTkComboBox(self.mathFrame,
                values=["10","100","1000"],
                width=100,
                height=30,
                corner_radius=10,
                state='readonly',
                command=lambda e : self.config.rangeNumber(e))

        CTkLabel(self.mathFrame,
                text='Addition : ',
                ).place(x=10,y=50)
        
        self.AdditionSwitch = CTkSwitch(self.mathFrame,
                                        text='',
                                        progress_color=self.style.Color01,
                                        command= lambda : self.config.Addition(self.AdditionSwitch.get()))
      
        
        CTkLabel(self.mathFrame,
                text='Subtraction : ',
                ).place(x=10,y=90)
        self.SubtractionSwitch = CTkSwitch(self.mathFrame,
                                           text='',
                                           progress_color=self.style.Color01,
                                           command= lambda : self.config.Subtraction(self.SubtractionSwitch.get()))

        
        CTkLabel(self.mathFrame,
                text='Multiplication : ',
                ).place(x=10,y=130)
        self.MultiplicationSwitch = CTkSwitch(self.mathFrame,
                                              text='',
                                              progress_color=self.style.Color01,
                                              command=lambda : self.config.Multiplication(self.MultiplicationSwitch.get()))
        

        CTkLabel(self.mathFrame,
                text='Division : ',
                ).place(x=10,y=170)
        self.DivisionSwitch = CTkSwitch(self.mathFrame,
                                        text='',
                                        progress_color=self.style.Color01,
                                        command=lambda : self.config.Division(self.DivisionSwitch.get()))

        
 

  
        self.lblSendTime = CTkLabel(frame,text='1ms')
        self.sendTime = CTkSlider(frame,from_=1,to=10000,
                                  width=400,
                                  progress_color=self.style.Color01,
                                  button_color=self.style.Color01,
                                  button_hover_color=self.style.Color02,
                                  command=lambda e: (self.lblSendTime.configure(text =F" {round(self.sendTime.get())}ms"),
                                                     self.config.sendTime(e)))
        self.sendTime.set(1)

        self.sendTime.place(x=10,y=200)
        self.lblSendTime.place(x=410,y=195)

        self.range_hack_input.place(x=120,y=10)
        self.hack_format_input.place(x=120,y=50)
        self.hack_progsses_format_input.place(x=120,y=90)
        self.range_hack_input.insert(0, "100")
        self.hack_format_input.set("100%")
        self.hack_progsses_format_input.set("=-")
        self.hack_text_format_input.place(x=120, y=130)
        # self.hack_text_format_input.insert(0,'hacking...!')

        self.range_math_input.place(x=120,y=10)
        self.AdditionSwitch.place(x=120,y=50)
        self.SubtractionSwitch.place(x=120,y=90)
        self.MultiplicationSwitch.place(x=120,y=130)
        self.DivisionSwitch.place(x=120,y=170)
        self.range_math_input.set('10')
# ---------------------------------------stiker frame ----------------------------------------
        self.brailleFrame = CTkFrame(self.frame,
                                  width=450,
                                 fg_color="#3D3D3D",)
        self.brailleTitle = CTkComboBox(self.brailleFrame,
                        values=[i[1] for i in self.db.load_braille()],
                        width=100,
                        height=30,
                        corner_radius=10,
                        state='readonly',
                        command=lambda e : (self.config.braille(e) ,engine.up_braille(e)))
        self.brailleTitle.place(x=10,y=10)
        
# ------------------------------------------------------------------------------------------------
        self.config = Config(self,db,engine)
        if self.moode_btn.get()=='hack':
            self.hackFrame.place(x=10,y=240)
        elif self.moode_btn.get()=='braille':
            self.brailleFrame.place(x=10,y=240)
        elif self.moode_btn.get()=='math':
            self.mathFrame.place(x=10,y=240)

    def show_input_chatType(self):
        self.input_chatType.place(x=10, y=80)
        self.input_key.place(x=160, y=80)
        self.add_chatType.place(x=220, y=80)
        self.del_chatType.place_forget()
    def hidden_input_chatType(self):
        self.input_chatType.place_forget()
        self.input_key.place_forget()
        self.add_chatType.place_forget()
        self.input_chatType.delete(0,END)
        self.input_key.delete(0,END)
        self.del_chatType.place(x=10, y=80)
    def check_input(self):
        self.input_key.configure(border_color='')
        self.input_chatType.configure(border_color='')

        types = self.db.load_chatTypes()  
        current_titles = [row[1] for row in types]

        if self.input_chatType.get().strip() == '':
            self.input_chatType.configure(border_color='red')
            return False
        if self.input_key.get().strip() == '' or len(self.input_key.get().strip()) > 1 :
            self.input_key.configure(border_color='red')
            return False
        if self.input_key.get().strip() not in string.ascii_letters + string.digits + string.punctuation:
            self.input_key.configure(border_color='red')
            return False
            
        if self.input_chatType.get().strip() in current_titles :
            self.input_chatType.configure(border_color='red')
            return False
        return True
    def show_confirm(self):
        self.hidden_input_chatType()
        self.cancel_del_btn.place(x=100, y=80)
        self.confirm_del_btn.place(x=150, y=80)
        self.lbl_del.place(x=10, y=80)
        self.del_chatType.place_forget()
    def hidden_confirm(self):
        self.lbl_del.place_forget()
        self.cancel_del_btn.place_forget()
        self.confirm_del_btn.place_forget()
        # self.del_chatType.place(x=10, y=80)
        
