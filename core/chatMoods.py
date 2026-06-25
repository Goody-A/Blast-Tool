from random import choice
from random import randint


class ChatMood:
    def __init__(self,engine ):
        self.engine = engine
        

    def setup_mainframe(self):
        if self.engine.mainframe:
            self.mainframe = self.engine.mainframe
            self.engine.mainframe.range_hack_reset.configure(command= lambda :( self.resetRange() , self.mainframe.config.hackStep("0") ))
    def wordGen(self):
        text = 'BlastTool'
        if self.engine.names :
            if self.engine.name_words:
                text = choice(self.engine.name_words + self.engine.normal_words)
            elif self.engine.normal_words:
                text = choice(self.engine.normal_words)
        else:
            if self.engine.normal_words:
                text = choice(self.engine.normal_words)
        if '$' in text :
            text = text.replace('$', choice(self.engine.names)[1])
        return text
    
    def hackGen(self):
        self.engine.h_state += 1
        self.mainframe.config.hackStep(self.engine.h_state)
        text = ""
        max_range = 1
        if self.mainframe.range_hack_input.get().isdigit()  :
            max_range = max(1,int(self.mainframe.range_hack_input.get()))
        display_format = self.mainframe.hack_format_input.get()
        porgsses_format = self.mainframe.hack_progsses_format_input.get()
        text_format = self.mainframe.hack_text_format_input.get()
          
        de = self.engine.h_state / int(max_range) * 100
        
        if porgsses_format and porgsses_format != "None":
            text += f"[{self.pro(de,porgsses_format[0],porgsses_format[-1])}] "

        if display_format and display_format != "None":
            if display_format == '100%':
                text += F"{round(de):0>2}% "
            elif display_format == '100/100' :
                text += F"{self.engine.h_state}/{max_range} "
            else :
                text += F"{self.engine.h_state} "

        if de > 100 :
            return ""

        if text_format :
            text += f"{text_format}"
    
        self.mainframe.range_hack_lbl.configure(text = f'Start {self.engine.h_state} To ')
        return text

    def pro(self,number,a,b):
        bars = max(0, min(10, int(number // 10)))
        return a * bars + b * (10 - bars)
    
   
    def resetRange (self):
        self.engine.h_state = 0
        self.mainframe.range_hack_lbl.configure(text = f'Start {self.engine.h_state} To ')
    


    def mathGen(self):
        max_range = self.mainframe.range_math_input.get()
        num1 = randint(1,int(max_range))
        num2 = randint(1,int(max_range))
        Addition = self.mainframe.AdditionSwitch.get()
        Subtraction = self.mainframe.SubtractionSwitch.get()
        Multiplication = self.mainframe.MultiplicationSwitch.get()
        Division = self.mainframe.DivisionSwitch.get()

        do = []
        if Addition : do.append("+")
        if Subtraction : do.append("-")
        if Multiplication : do.append("*")
        if Division : do.append("/")

        if not do : return ""

        
        d = choice(do)
        if d in ("-", "/"):
            num1, num2 = max(num1, num2), min(num1, num2)

        p =eval(F"{num1} {d} {num2}")

        return f"{num1:0>{len(max_range)}} {d} {num2:0>{len(max_range)}} = {round(p):0>2}"