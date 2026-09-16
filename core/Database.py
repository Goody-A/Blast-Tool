import sqlite3 



class DataBase :
    def __init__(self,app):
        self.app = app
        self.conn = sqlite3.connect('data.db')
        self.cur = self.conn.cursor()

    def createDB(self):
        self.cur.execute(f"CREATE TABLE IF NOT EXISTS chatType(id INTEGER PRIMARY KEY AUTOINCREMENT,title TEXT,key TEXT )")
        self.cur.execute(f"CREATE TABLE IF NOT EXISTS word(id INTEGER PRIMARY KEY AUTOINCREMENT,text TEXT,active INTEGER )")
        self.cur.execute(f"CREATE TABLE IF NOT EXISTS name(id INTEGER PRIMARY KEY AUTOINCREMENT,text TEXT,active INTEGER )")
        self.cur.execute(f"CREATE TABLE IF NOT EXISTS braille(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,braille TEXT )")
        self.cur.execute(f"CREATE TABLE IF NOT EXISTS setting(id INTEGER PRIMARY KEY AUTOINCREMENT,key TEXT,value INTEGER )")
        self.conn.commit()

    def add_chatType(self,title,key):
        self.cur.execute(f"INSERT INTO chatType (title,key) VALUES (?,?)", (title,key))
        self.conn.commit()

    def load_chatTypes(self):
        solid_chat = self.get_chatType("normal")
        if not solid_chat :
            self.add_chatType("normal","")
            self.conn.commit()
        self.cur.execute(f"SELECT * FROM chatType")
        return self.cur.fetchall()
    
    def get_chatType(self,title):
        self.cur.execute(f"SELECT * FROM chatType WHERE title = ?",(title,))
        return self.cur.fetchone()
    
    def delete_chatType(self,title):
        self.cur.execute(f"DELETE FROM chatType WHERE title = ?",(title,))
        self.conn.commit()

    # ----------------------------------[word]--------------------------------------


    def load_word(self):
        self.cur.execute(f"SELECT * FROM word ORDER BY id DESC")
        return self.cur.fetchall()
    
    # def load_word(self, limit=None, offset=None):
    #     query = "SELECT * FROM word ORDER BY id DESC"

    #     if limit is not None:
    #         query += f" LIMIT {limit}"

    #     if offset is not None:
    #         query += f" OFFSET {offset}"

    #     self.cur.execute(query)
    #     return self.cur.fetchall()
    
    def get_word(self):
        self.cur.execute(f"SELECT * FROM word WHERE active = 1")
        return self.cur.fetchall()

    def count_word(self):
        self.cur.execute(f"SELECT COUNT(*) FROM word")
        return self.cur.fetchone()[0]
    
    def count_active_word(self):
        self.cur.execute(f"SELECT COUNT(*) FROM word WHERE active = ? ",(1,))
        return self.cur.fetchone()[0]
    
    def add_word(self,text):
        self.cur.execute(f"INSERT INTO word (text,active) VALUES (?,?)",(text,1))
        self.conn.commit()

    def delete_all_word(self):
        self.cur.execute(f"DELETE FROM word")
        self.conn.commit()

    def delete_word(self,text):
        self.cur.execute(f"DELETE FROM word WHERE text = ?",(text,))
        self.conn.commit()

    def inactive_all_word(self):
        self.cur.execute(F'UPDATE word SET active = 0')
        self.conn.commit()

    def active_all_word(self):
        self.cur.execute(F'UPDATE word SET active = 1')
        self.conn.commit()
        
    def inactive_word(self,text):
        self.cur.execute(F'UPDATE word SET active = 0 WHERE text = ? ',(text,))
        self.conn.commit()

    def active_word(self,text):
        self.cur.execute(F'UPDATE word SET active = 1 WHERE text = ? ',(text,))
        self.conn.commit()


# ------------------------------[names]--------------------------------------------------

    def load_name(self):
        self.cur.execute(f"SELECT * FROM name ORDER BY id DESC")
        return self.cur.fetchall()
    
    def get_name(self):
        self.cur.execute(f"SELECT * FROM name WHERE active = 1")
        return self.cur.fetchall()

    def count_name(self):
        self.cur.execute(f"SELECT COUNT(*) FROM name")
        return self.cur.fetchone()[0]
    
    def count_active_name(self):
        self.cur.execute(f"SELECT COUNT(*) FROM name WHERE active = ? ",(1,))
        return self.cur.fetchone()[0]
    
    def add_name(self,text):
        self.cur.execute(f"INSERT INTO name (text,active) VALUES (?,?)",(text,1))
        self.conn.commit()

    def delete_all_name(self):
        self.cur.execute(f"DELETE FROM name")
        self.conn.commit()

    def delete_name(self,text):
        self.cur.execute(f"DELETE FROM name WHERE text = ?",(text,))
        self.conn.commit()

    def inactive_all_name(self):
        self.cur.execute(F'UPDATE name SET active = 0')
        self.conn.commit()

    def active_all_name(self):
        self.cur.execute(F'UPDATE name SET active = 1')
        self.conn.commit()
        
    def inactive_name(self,text):
        self.cur.execute(F'UPDATE name SET active = 0 WHERE text = ? ',(text,))
        self.conn.commit()

    def active_name(self,text):
        self.cur.execute(F'UPDATE name SET active = 1 WHERE text = ? ',(text,))
        self.conn.commit()



# -----------------------------------[Braille]----------------------------------

    def get_braille(self,name):
        self.cur.execute(f"SELECT * FROM braille WHERE name = ?",(name,))
        return self.cur.fetchone()
    def count_braille(self):
        self.cur.execute(f"SELECT COUNT(*) FROM braille")
        return self.cur.fetchone()[0]
    def add_braille(self,name,braille):
        self.cur.execute(f"INSERT INTO braille (name,braille) VALUES (?,?)",(name,braille))
        self.conn.commit()
    def delete_braille(self,name):
        self.cur.execute(f"DELETE FROM braille WHERE name = ?",(name,))
        self.conn.commit()
    def load_braille(self):
        self.cur.execute(f"SELECT * FROM braille ORDER BY id DESC")
        return self.cur.fetchall()

# -----------------------------------[config]----------------------------------
    
    def add_config(self,key,value):
        self.cur.execute(f"INSERT INTO setting (key,value) VALUES (?,?)",(key,value))
        self.conn.commit()

    def get_config(self,key):
        self.cur.execute(f"SELECT * FROM setting WHERE key =?",(key,))
        return self.cur.fetchone()
    
    def update_value(self,value,key):
        self.cur.execute(F'UPDATE setting SET value = ? WHERE key = ? ',(value,key))
        self.conn.commit()
