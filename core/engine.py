import pyautogui
from pynput import keyboard
import time
from .chatMoods import ChatMood
from tkinter import filedialog
from time import ctime
import pyperclip
import string

class Engine:
    def __init__(self,app):
        self.app = app
        self.db = app.db
        self.chat_type = None
        self.chat_mood = 'word'
        self.h_state = 0
        self.app.after(1,self.start)
        self.run = False
        self.lis = keyboard.Listener(on_press=self.on_pr,on_release=self.on_rl)
        self.lis.start()
        self.names = self.db.get_name()
        self.name_words = []
        self.normal_words= []
        self.brailles= []
        self.brailleSelect = None
        self.update_words()
        self.mainframe = None
        self.chatMood = ChatMood(self)

    def on_pr(self,e):
        global run
        if e == keyboard.Key.end: self.run = True
    def on_rl(self,e):
        global run
        if e == keyboard.Key.end: self.run = False

    def chatType(self,e,app):
        app.hidden_confirm()
        self.chat_type = e
        app.input_chatType.focus_set()
        if e == '+':
            app.show_input_chatType()
            app.add_chatType.configure(command = lambda : self.chatTypeAdd(app,
                app.input_chatType.get(),app.input_key.get()))
        elif e == 'normal' :
            app.hidden_input_chatType()
            app.del_chatType.place_forget()
        else:
            app.hidden_input_chatType()

    def chatTypeAdd(self,app,title,key):
        if app.check_input() == False : return
        self.db.add_chatType(title,key)
        types = self.db.load_chatTypes()
        titles = [row[1] for row in types]
        app.btn.configure(values=titles+["+"])
        app.hidden_input_chatType()
        app.btn.set(title)
        self.chat_type = title

    def chatTypeDel(self, app):
        app.show_confirm()
        app.confirm_del_btn.configure(command=lambda: self.chatTypeDelete(app))
        app.cancel_del_btn.configure(command=lambda:( app.hidden_confirm(),app.del_chatType.place(x=10, y=80)))

    def chatTypeDelete(self,app):
        if not app.btn.get():return
        select = app.btn.get()
        types = self.db.load_chatTypes()
        titles = [row[1] for row in types]
        if select not in titles : 
            app.hidden_confirm()    
            return
        self.db.delete_chatType(select)
        types = self.db.load_chatTypes()
        titles = [row[1] for row in types]
        app.btn.configure(values=titles+["+"])
        app.hidden_confirm()    
    
    def start(self):
        if self.run : 
            key = self.db.get_chatType(self.chat_type)
            if self.chat_mood == 'word':
                if key:
                    pyautogui.press(key[2])
                pyautogui.write(self.chatMood.wordGen())

            if self.chat_mood == 'hack':
                if key:
                    pyautogui.press(key[2])
                pyautogui.write(self.chatMood.hackGen())

            if self.chat_mood == 'math':
                if key:
                    pyautogui.press(key[2])
                pyautogui.write(self.chatMood.mathGen())

            if self.chat_mood == 'braille':
                if self.brailleSelect :
                    b = self.db.get_braille(self.brailleSelect)[2]
                    line = b.splitlines()
                    for i in line :
                        pyperclip.copy(i)
                        if key:
                            pyautogui.press(key[2])
                        time.sleep(0.3)
                        pyautogui.hotkey("ctrl","v")
                        pyautogui.press("enter")
                        time.sleep(0.03)

            if self.chat_mood == 'clock':
                if key:
                    pyautogui.press(key[2])
                i = time.ctime().index(':')
                time_m = time.ctime()[i-2:i+6]
                pyautogui.write(time_m)

            pyautogui.press('enter')
        self.app.after(int(self.mainframe.sendTime.get()),self.start)



    def import_words(self,app):
        filepath = filedialog.askopenfilename(filetypes=[("Text Files", "*.bt")])
        if not filepath: return
        with open(filepath, "r", encoding="utf-8") as f:
            words = [line.strip() for line in f]
        db_words = [i[1] for i in self.db.load_word()]

        newwords = []
        for i in words:
            if i not in newwords:
                newwords.append(i)

        for i in newwords:
            if i not in db_words and self.check(i) :
                self.db.add_word(i)
            
        self.update_words()
        app.updateword()
        app.updateInfo()


    def export_words(self):
        filepath = filedialog.asksaveasfilename(defaultextension=".bt",filetypes=[("Text Files", "*.bt")])
        if not filepath:return
        with open(filepath, "w", encoding="utf-8") as f:
            names = [i[1] for i in self.db.load_word()]
            for i in names :
                f.write(f"{i}\n")


    def import_names(self,app):
        filepath = filedialog.askopenfilename(filetypes=[("Text Files", "*.bt")])
        if not filepath: return
        with open(filepath, "r", encoding="utf-8") as f:
            names = [line.strip() for line in f]
        db_names = [i[1] for i in self.db.load_name()]
        newnames = []
        for i in names:
            if i not in newnames:
                newnames.append(i)
        for i in newnames:
            if i not in db_names and self.check(i) :
                self.db.add_name(i)
            
        self.update_names()
        app.updatename()
        app.updateInfo()


    def export_names(self):
        filepath = filedialog.asksaveasfilename(defaultextension=".bt",filetypes=[("Text Files", "*.bt")])
        if not filepath:return
        with open(filepath, "w", encoding="utf-8") as f:
            names = [i[1] for i in self.db.load_name()]
            for i in names :
                f.write(f"{i}\n")


    def check(self,text):
        if text == '' : return False
        for i in text :
            if i not in string.ascii_letters + string.digits + string.punctuation + ' ' :
                return False
        return True
    
    def change_mood(self, app,mood):
        app.hackFrame.place_forget()
        app.mathFrame.place_forget()
        app.brailleFrame.place_forget()
        self.chat_mood = mood
        if mood == "hack":
            app.hackFrame.place(x=10,y=240)
        if mood == "math":
            app.mathFrame.place(x=10,y=240)
        if mood == "braille":
            app.brailleFrame.place(x=10,y=240)
        
        

# --------------------------------[word]-----------------------------------

    
    def wordAdd (self,app):
        self.db.add_word(app.input.get())
        app.updateword()
        app.updateInfo()
        app.input.delete(0,'end')
        self.update_words()

    def wordDelAll (self,app):
        if not app.delAllState :
            app.delAllState = 1
            self.resetDeleteButton(app,5)
        else :
            self.db.delete_all_word()
            app.updateword()
            app.updateInfo()
            app.btn_del_all.configure(text = 'DELETE ALL')
            app.delAllState = 0
        self.update_words()
        
    def resetDeleteButton(self, app,sec):
        if sec > 0:
            app.btn_del_all.configure(
                text=f"Click Agian! ({sec}s)"
            )
            self.app.after(
                1000,
                lambda: self.resetDeleteButton(app, sec - 1)
            )
        else:
            app.btn_del_all.configure(text="DELETE ALL")
            app.delAllState = 0

    def update_words(self):
        self.name_words.clear()
        self.normal_words.clear()
        words = [i[1] for i in self.db.get_word()]
        for word in words:
            if "$" in word:
                self.name_words.append(word)
            else:
                self.normal_words.append(word)


# --------------------------------[name]-----------------------------------


    def nameAdd (self,app):
        self.db.add_name(app.input.get())
        app.updatename()
        app.updateInfo()
        app.input.delete(0,'end')
        self.update_names()

    def nameDelAll (self,app):
        if not app.delAllState :
            app.delAllState = 1
            self.resetDeleteButton2(app,5)
        else :
            self.db.delete_all_name()
            app.updatename()
            app.updateInfo()
            app.btn_del_all.configure(text = 'DELETE ALL')
            app.delAllState = 0
        self.update_names()
        
    def resetDeleteButton2(self, app,sec):
        if sec > 0:
            app.btn_del_all.configure(
                text=f"Click Agian! ({sec}s)"
            )
            self.app.after(
                1000,
                lambda: self.resetDeleteButton2(app, sec - 1)
            )
        else:
            app.btn_del_all.configure(text="DELETE ALL")
            app.delAllState = 0

    def update_names(self):
        self.names = self.db.get_name()




# ----------------------------------------braille-------------------------------

    def brailleAdd(self,app):
        self.db.add_braille(app.input.get(),app.body.get('1.0','end-1c'))
        app.updatebraille()
        app.updateInfo()
        app.input.delete(0,'end')
        app.body.delete('1.0','end')
        self.update_braille()
   
    def update_braille(self):
        self.brailles = self.db.load_braille()
        self.mainframe.brailleTitle.configure(values=[i[1] for i in self.db.load_braille()])

    def up_braille(self,e):
        self.brailleSelect = e