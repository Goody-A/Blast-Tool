from customtkinter import *
from .mainframe import MainFrame
from .wordframe import WordFrame
from .nameframe import NameFrame
from .brailleframe import BrailleFrame
from .style import Style
class Tabview:
    def __init__(self,app):
        self.app = app
        self.style = Style()
        self.font = CTkFont(family="vazir",weight='bold')
        self.tabview = CTkTabview(app,
                                  segmented_button_fg_color = "#1A1A1A",
                                segmented_button_selected_color = self.style.Color01,
                                segmented_button_selected_hover_color = self.style.Color02, 
                                segmented_button_unselected_color = "#2A2A2A",
                                segmented_button_unselected_hover_color = "#3A3A3A",
                                border_color=self.style.Color01,
                                border_width=1,
                                corner_radius=10,)
        self.tabview._segmented_button.configure(
            font=CTkFont(family="Segoe UI", size=13, weight="bold"),
            # text_color="#D3D317",

            corner_radius=10,
            
        )
        self.tabview.pack(fill="both", expand=True,padx=5,pady=5)
        self.mainframe = MainFrame(self.tabview.add("Main"),self.app.engine,self.app.db)
        WordFrame(self.tabview.add('Words'),self.app.engine,self.app.db)
        NameFrame(self.tabview.add("Names"), self.app.engine, self.app.db)
        BrailleFrame(self.tabview.add("Braille"), self.app.engine, self.app.db)
        # tab3 = self.tabview.add("Setting")

        self.app.engine.mainframe = self.mainframe
        self.app.engine.chatMood.setup_mainframe() 



        tab4 = self.tabview.add("Help")
        help_frame = CTkScrollableFrame(tab4)
        help_frame.pack(fill="both", expand=True, padx=10, pady=10)


        help_text = """                       BlastTool - Auto Chat Sender v1.0

 What is BlastTool?
BlastTool is an automated text sending tool that can 
send messages automatically to other applications.

How to Use:

1 Main Tab:
• Chat Types: Add different chat types with shortcut keys
• Moods: Choose between 4 different text modes:
- Word: Send random words from database
- Hack: Send fake hacking progress with percentages
- Math: Send random math equations
- Clock: Send current time
• Send Interval: Control how fast messages are sent 
(1ms - 10,000ms)

2 Words Tab:
• Add/Remove words to send randomly
• Activate/Deactivate words
• Import/Export word lists (.bt files)
• $ symbol replaces with random names from Names tab

3 Names Tab:
• Manage names for word replacement
• Use $ in words to replace with random names
• Import/Export name lists

4 Settings:
• Press END key to start/stop sending
• Each chat type has its own shortcut key
• Configure ranges and formats in Hack mode
• Choose math operations in Math mode

  Hotkeys:
• END Key: Start/Stop sending messages
• Chat Type Keys: Configure in Main tab for each type

  Configuration:
• Settings are saved automatically
• Database: data.db (SQLite)
• Import/Export: .bt text files

Created by Loox - Enjoy! 
        """

        help_label = CTkLabel(
            help_frame, 
            text=help_text,
            justify="left",
            font=self.style.font,
            text_color="#B6B6B6"
        )
        help_label.pack(pady=10, padx=10, anchor="w")

