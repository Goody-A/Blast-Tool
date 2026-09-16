



class Config:
    def __init__ (self,app,db,engine):
        self.app = app 
        self.db = db
        self.engine = engine
        self.chatmood()
        self.hackStep()
        self.DPformat()
        self.PRformat()
        self.textformat()
        self.rangeNumber()
        self.Addition()
        self.Subtraction()
        self.Multiplication()
        self.Division()
        self.braille()
        self.sendTime()


    def chatmood (self,e=None):
        key = self.db.get_config("chatmood")
        if e :
            if not key :
                self.db.add_config("chatmood", e)
            else :
                self.db.update_value(e,'chatmood')
        else :
            if not key :                                                                                                                                                                                
                self.db.add_config("chatmood","word")
                key = self.db.get_config("chatmood")
            self.app.moode_btn.set(key[2])
            self.engine.chat_mood = key[2]

    def hackStep (self,e=None):
        key = self.db.get_config("hackstep")
        if e :
            if not key :
                self.db.add_config("hackstep", e)
            else :
                self.db.update_value(e,'hackstep')
        else :
            if not key :
                self.db.add_config("hackstep",0)
                key = self.db.get_config("hackstep")
            self.app.range_hack_lbl.configure(text=f"Start {key[2]} To ")
            self.engine.h_state = int(key[2])
            

    def DPformat (self,e=None):
        key = self.db.get_config("DPformat")
        if e :
            if not key :
                self.db.add_config("DPformat", e)
            else :
                self.db.update_value(e,'DPformat')
        else :
            if not key :
                self.db.add_config("DPformat","100%")
                key = self.db.get_config("DPformat")
            self.app.hack_format_input.set(key[2])

    def PRformat (self,e=None):
        key = self.db.get_config("PRformat")
        if e :
            if not key :
                self.db.add_config("PRformat", e)
            else :
                self.db.update_value(e,'PRformat')
        else :
            if not key :
                self.db.add_config("PRformat","=-")
                key = self.db.get_config("PRformat")
            self.app.hack_progsses_format_input.set(key[2])
            
    def textformat (self,e=None):
        key = self.db.get_config("textformat")
        if e is not None:
            if not key :
                self.db.add_config("textformat", e)
            else :
                self.db.update_value(e,'textformat')
        else :
            if not key :
                self.db.add_config("textformat","Haking...!")
                key = self.db.get_config("textformat")
            self.app.hack_text_format_input.delete(0, "end")
            self.app.hack_text_format_input.insert(0,key[2])

    def sendTime (self,e=None):
        key = self.db.get_config("sendTime")
        if e :
            if not key :
                self.db.add_config("sendTime", e)
            else :
                self.db.update_value(e,'sendTime')
        else :
            if not key :
                self.db.add_config("sendTime","1")
                key = self.db.get_config("sendTime")
            self.app.sendTime.set(key[2])
            self.app.lblSendTime.configure(text=f"{round(key[2])}ms")


        


    # ----------------math-------------------------

    def rangeNumber(self,e=None):
        key = self.db.get_config("rangenumber")
        if e :
            if not key :
                self.db.add_config("rangenumber", e)
            else :
                self.db.update_value(e,'rangenumber')
        else :
            if not key :
                self.db.add_config("rangenumber","10")
                key = self.db.get_config("rangenumber")
            
            self.app.range_math_input.set(key[2])

    def Addition(self,e=None):
        key = self.db.get_config("Addition")
        if e != None:
            if not key :
                self.db.add_config("Addition", e)
            else :
                self.db.update_value(e,'Addition')
        else :
            if not key :
                self.db.add_config("Addition","1")
                key = self.db.get_config("Addition")
            if key[2] == 1:
                self.app.AdditionSwitch.select()
            else :
                self.app.AdditionSwitch.deselect()

    def Subtraction(self,e=None):
        key = self.db.get_config("Subtraction")
        if e != None:
            if not key :
                self.db.add_config("Subtraction", e)
            else :
                self.db.update_value(e,'Subtraction')
        else :
            if not key :
                self.db.add_config("Subtraction","1")
                key = self.db.get_config("Subtraction")
            if key[2] == 1:
                self.app.SubtractionSwitch.select()
            else :
                self.app.SubtractionSwitch.deselect()

    def Multiplication(self,e=None):
        key = self.db.get_config("Multiplication")
        if e != None:
            if not key :
                self.db.add_config("Multiplication", e)
            else :
                self.db.update_value(e,'Multiplication')
        else :
            if not key :
                self.db.add_config("Multiplication","1")
                key = self.db.get_config("Multiplication")
            if key[2] == 1:
                self.app.MultiplicationSwitch.select()
            else :
                self.app.MultiplicationSwitch.deselect()

    def Division(self,e=None):
        key = self.db.get_config("Division")
        if e != None:
            if not key :
                self.db.add_config("Division", e)
            else :
                self.db.update_value(e,'Division')
        else :
            if not key :
                self.db.add_config("Division","1")
                key = self.db.get_config("Division")
            if key[2] == 1:
                self.app.DivisionSwitch.select()
            else :
                self.app.DivisionSwitch.deselect()



# -----------------------[braille]--------------------------------
    def braille(self,e=None):
        key = self.db.get_config("braille")
        if e != None:
            if not key :
                self.db.add_config("braille", e)
            else :
                self.db.update_value(e,'braille')
        else :
            if not key :
                self.db.add_config("braille","")
                key = self.db.get_config("braille")
            print(key[2])
            self.app.brailleTitle.set(key[2])
            self.engine.up_braille(key[2])