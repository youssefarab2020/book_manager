import sqlite3 as sql
path=r"database\database.db"

#pour tous new entree=============================================1
def creation():
    
    con=sql.connect(path)
    cursor=con.cursor()
    cursor.execute("create table users (id_user integer primary key AUTOINCREMENT,name text )")
    con.close()

#ajouter un user==================================================2
def newUser(name):
    con=sql.connect(path)
    cursor=con.cursor()
    cursor.execute("""
                                INSERT INTO USERS (name) 
                                    VALUES
                                    (?)
                    """,(name,))
    con.commit()
    con.close()

#afficher user ===================================================================3
def afficherUser(id):
    con=sql.connect(path)
    cursor=con.cursor()  
    cursor.execute("""
                        select * from users where id_user = ?""",(id,)) 
    liste =cursor.fetchone() 
    return liste


#delete un user par id =========================================================4
def deleteUser(id):
    con=sql.connect(path)
    cursor=con.cursor()
    cursor.execute(""" DELETE FROM USERS 
                   WHERE ID_user = ?
                            """,(id,))
    con.commit()
    con.close()





#test=====================================================

# newUser("youssef")
# print(afficherUser(1))
# newUser("mohamed") 

deleteUser(2) 


