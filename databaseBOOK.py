import sqlite3 as sql
path=r"database\database.db"

#pour tous new entree=============================================1
def creation():
    try : 
        con=sql.connect(path)
        cursor=con.cursor()
        cursor.execute("create table books (id_book integer primary key AUTOINCREMENT,title text ,author text ,pages integer)")
        
    except Exception as e :
        print("Erreur:",e)  
    finally :
        con.close()

#ajouter un book==================================================2
def newBook(title ,author ,pages):
    try:
        con=sql.connect(path)
        cursor=con.cursor()
        cursor.execute("""
                                    INSERT INTO books (title ,author ,pages) 
                                        VALUES
                                        (?,?,?)
                        """,(title ,author ,pages))
        con.commit()
        
    except Exception as e :
        print("Erreur:",e) 
    else:
        print("ajouter valide")     
    finally :
        con.close()


#afficher book ===================================================================3
def afficherbook(id):
    try:
        con=sql.connect(path)
        cursor=con.cursor()  
        cursor.execute("""
                            select * from books where id_book = ?""",(id,)) 
        liste =cursor.fetchone() 
        return liste
    except Exception as e :
        print("Erreur:",e)  
    finally :
        con.close()


#delete un book par id =========================================================4
def deletebook(id):
    try:
        con=sql.connect(path)
        cursor=con.cursor()
        cursor.execute(""" DELETE FROM bookS 
                    WHERE ID_book = ?
                                """,(id,))
        con.commit()
    except Exception as e :
        print("Erreur:",e)
    else :
        print("supprition valide")  
    finally :
        con.close()
# def modificationBook(id,title =None,author=None ,pages=None):
#     try :
#         con=sql.connect(path)
#         cursor=con.cursor()
#         if title is not None:
#             cursor.execute("update Books set title=? where id_book =?",(title,id))
#             con.commit()
#         if author is not None:
#             cursor.execute("update Books set author=? where id_book =?",(author,id))
#             con.commit()
#         if pages is not None:
#             cursor.execute("update Books set pages=? where id_book =?",(pages,id))
#             con.commit()
#     except Exception as e :
#         print("Erreur:",e)
#     else :
#         print("Modification valide")  
#     finally :
#         con.close()


def modificationBook(id,title =None,author=None ,pages=None):
    try:
        con=sql.connect(path)
        modifiction=[]
        values=[]
        if title is not None :
            modifiction.append("title = ?")
            values.append(title)
        if author is not None :
            modifiction.append("author = ?")
            values.append(author)
        if pages is not None :
            modifiction.append("pages = ?")
            values.append(pages)
        if  modifiction:
            query=f"UPDATE BOOKS SET {", ".join(modifiction)} where id_book=?" 
            values.append(id)
            cursor=con.cursor()
            cursor.execute(query,values)
            con.commit()
    except Exception as e :
        print("Erreur:",e)
    else :
        print("Modification valide")  
    finally :
        con.close()   
            

                     


    





#test=====================================================
 
# creation()

# newBook("book1","youssef",276)
# newBook("book2","youssef",276)
# print(afficherbook(2))
# deletebook(1)
# print(afficherbook(2))
# modificationBook(4,title="jjh")
# print(afficherbook(4))

