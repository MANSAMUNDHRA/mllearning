import sqlite3
conn=sqlite3.connect('memory.db')
c=conn.cursor()
c.execute("""CREATE TABLE name (
          firstname text ,
          lastname text ,
          age integer)
         """) 

c.execute("INSERT INTO name VALUES ('MAAN','KUMAR',20)")
conn.commit()
conn.close()