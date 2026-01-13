import mysql.connector
import random
con = mysql.connector.connect(host='localhost',user='root',password='@ishika64')
cur = con.cursor()
try:
    cur.execute("CREATE DATABASE Library")
except:
    None
con = mysql.connector.connect(host="localhost",user="root",password='@ishika64',database="Library")
cur = con.cursor()
con.autocommit = True
try:
    cur.execute('CREATE TABLE BOOK_INFO(BOOK_ID VARCHAR(5) NOT NULL PRIMARY KEY,TITLE varchar(20),AUTHOR varchar(13),PUBLISHER varchar(15),GENRE varchar(10),STOCK integer)')
                
    cur.execute("""INSERT INTO BOOK_INFO(BOOK_ID, TITLE, AUTHOR, PUBLISHER, GENRE, STOCK)VALUES
               ('TPW01', 'TINKER', 'P.J KELLY', 'WHITEHALL', 'COMEDY',2),
               ('BSW02', 'BLACK', 'SIERRA', 'WHITEHALL', 'ADVENTURE', 0),
               ('BHB03', 'BELLBOTTOM', 'HANNAH', 'BLUEBERRY', 'SATTIRE', 1),
               ('CJR04', 'CANNIBAL', 'JAYDEN', 'RED HOUSE', 'FAMILY', 1),
               ('HSS05', 'HACKBETH', 'SHAKESBEER', 'SILVER', 'ROMANCE', 3)""")
    cur.execute("CREATE TABLE STUDENT_INFO(S_ID INTEGER, NAME varchar(15), CLASS INTEGER(2), SECTION varchar(1), BOOK_ID varchar(20) DEFAULT \'NO ISSUE\')")
                
    cur.execute("""INSERT INTO STUDENT_INFO(S_ID, NAME, CLASS, SECTION) VALUES
               (1000, 'HARSHITA', 12, 'A'),
               (1004, 'LAKSHITA', 12, 'A'),
               (1001, 'YADAV', 12, 'C'),
               (1002, 'TARANJEET', 12, 'D'),
               (1003, 'AAYUSH', 12, 'E'),
               (1005, 'ANUSHA', 12, 'A')""")
except:
    print("DATABASE IS READY TO USE")

def createid():
    b1 = title[0]
    b2 = author[0]
    b3 = publisher[0]
    x = random.randint(0,9)
    b_id = b1+b2+b3+"0"+str(x)
    return b_id.upper()
def studentrecords():
    cur.execute("SELECT * FROM STUDENT_INFO ORDER BY NAME")
    records = cur.fetchall()
    print("STUDENT DETAILS")
    i=1
    for x in records:
        print(i,x[0],[1],x[2],x[3],x[4],sep = "\t\t\t")
        i = i+1
    print("\n")

#to search the records and display a particular record
def searchrecord():
    global title
    title = input("ENTER THE NAME OF THE BOOK YOU WISH TO SEARCH:")
    cur.execute("SELECT TITLE FROM BOOK_INFO WHERE STOCK > 0")
    records = cur.fetchall()
    global ch
    ch= 0
    for x in records:
        if x[0].lower()==title.lower():
            ch = 1
            query = "SELECT * FROM BOOK_INFO WHERE TITLE = \'"+title+"\'"
            cur.execute(query)
            result = cur.fetchall()
            print("BOOK_ID","TITLE","AUTHOR","PUBLISHER","GENRE","STOCK",sep = "\t\t",end = "\n\n")
            for x in result:
                print(x[0],x[1],x[2],x[3],x[4],str([5]),sep = "\t\t")
    if ch == 0:
        print("book not found")
    print("\n")
while True:
    print("\n")
    print("\t\t\tWELCOME TO LIBRARY MANAGMENT SYSTEM")
    host_name = input("Enter your name:")
    print("hello!", host_name)
    print("YOU CAN PERFORM THE FOLLOWING OPERATIONS IN THE SYSTEM")
    print("""
             1. Display the books present in the Library
             2. search a specific title in the Library
             3. add a new book to the Library
             4. remove a book from the Library
             5. update the stock of a specific book
             6. issue a book to student
             7. return the book for a student
             8. exit the system
        """)
    choice = int(input("enter your choice(1-9):"))
    if str(choice) not in "123456789":
        print("Invalid Choice!!")

    elif choice==1:
        #to display the records
        cur.execute("SELECT * FROM BOOK_INFO WHERE STOCK >0")
        records = cur.fetchall()
        print("DETAILS OF BOOKS AVAILABLE\n")
        i = 1
        for x in records:
            print(i,x[0],x[1],x[2],x[3],x[4],[5],sep= "t\t\t")
            i = i+1
    elif choice == 2:
        searchrecord()

    elif choice == 3:
        #to add a record
        title = input("ENTER THE NAME OF THE BOOK:")
        author = input("THE NAME OF THE AUTHOR:")
        publisher = input("THE PUBLISHER OF THE BOOK:")
        genre = input("THE GENRE:")
        stock = input("NUMBER OFBOOKS (STOCK):")
        book_id = createid()
        print("BOOK ID"+book_id)
        query = "INSERT INTO BOOK_INFO VALUES(\'"+book_id+"\',\'"+title.upper()+"\',\'"+author.upper()+"\',\'"+publisher.upper()+"\',\'"+genre.upper()+"\',"+stock+");"
        cur.execute(query)
        print("the book has been added.")
        #to show that the record has been added
        query2 = "SELECT * FROM BOOK_INFO WHERE TITLE = \'"+title+"\' "
        cur.execute(query2)
        result = cur.fetchall()
        print("BOOK_ID", "TITLE", "AUTHOR", "PUBLISHER", "GENRE", "STOCK", sep = "\t\t\t", end = "\n\n")
        for x in result:
            print(x[0]+"\t\t\t"+x[1]+"\t\t\t"+x[2]+"\t\t\t"+x[3]+"\t\t\t"+x[4]+"\t\t\t"+str(x[5]))
    elif choice ==4:
        #to remove a record
        searchrecord()
        if ch == 1:
            author = input("THE NAME OF THE AUTHOR:")
            query = "DELETE FROM BOOK_INFO WHERE TITLE = \'"+title+"\' AND AUTHOR = \'"+author+"\'"
            cur.execute(query)
            print("The book "+title+" has been removed from the library records")

    elif choice == 5:
            #update the record
            searchrecord()
            stock = input("Enter the new stock value:")
            author = input("Enter the name of the author:")
            query = "UPDATE BOOK_INFO SET STOCK = "+stock+" WHERE TITLE = \'"+title.upper()+"\' AND AUTHOR = \'"+author.upper()+"\'"
            cur.execute(query)
            query2 = "SELECT * FROM BOOK_INFO WHERE TITLE = \'"+title.upper()+"\' AND AUTHOR = \'"+author.upper()+"\' "
            cur.execute(query2)
            result = cur.fetchall()
            print("BOOK_ID", "TITLE", "AUTHOR", "PUBLISHER", "GENRE", "STOCK", sep = "\t\t\t", end = "\n\n")
            for x in result:
                print(x[0]+"\t\t\t"+x[1]+"\t\t\t"+x[2]+"\t\t\t"+x[3]+"\t\t\t"+x[4]+"\t\t\t"+str([5]))

    elif choice == 6:
        studentrecords()
        searchrecord()
        if ch == 1:
            book_id = input("ENTER THE BOOK ID TO ISSUE:")
            s_id = input("ENTER THE STUDENT ID TO ISSUE A BOOK:")
            print("\n")
            query = "UPDATE STUDENT_INFO SET BOOK_ID = \'"+book_id.upper()+"\' WHERE S_ID = "+s_id
            query3 = "UPDATE BOOK_INFO SET STOCK = STOCK-1 WHERE BOOK_ID = \'"+book_id+"\' "
            cur.execute(query)
            cur.execute(query3)
            print("BOOKS ISSUED:-\n")
            query2 = """SELECT BOOK_INFO.BOOK_ID, BOOK_INFO.TITLE, BOOK_INFO.STOCK, STUDENT_INFO.S_ID, STUDENT_INFO.NAME, STUDENT_INFO.CLASS, STUDENT_INFO.SECTION
            FROM BOOK_INFO, STUDENT_INFO WHERE BOOK_INFO.BOOK_ID= STUDENT_INFO.BOOK_ID"""
            cur.execute(query2)
            records = cur.fetchall()
            for i in records:
                print(i[0],i[1],i[2],i[3],i[4],i[5],i[6], sep = "\t\t\t")
    elif choice==7:
        studentrecords()
        s_id = int(input("ENTER THE STUDENT ID TO RETURN THE BOOK:"))
        cur.execute("SELECT S_ID FROM STUDENT_INFO")
        result = cur.fetchall()
        check = 0
        for x in result:
            if x[0] == s_id:
                book_id = input("ENTER THE BOOK ID TO RETURN:")
                check = 1
                query = "UPDATE STUDENT_INFO SET BOOK_ID = \'NO ISSUE\' WHERE S_ID = "+str(s_id)
                query3 = "UPDATE BOOK_INFO SET STOCK = STOCK+1 WHERE BOOK_ID = \'"+book_id+"\' "
                cur.execute(query)
                cur.execute(query3)
                query2 = """SELECT BOOK_INFO.BOOK_ID, BOOK_INFO.TITLE, BOOK_INFO.STOCK, STUDENT_INFO.S_ID, STUDENT_INFO.NAME, STUDENT_INFO.CLASS, STUDENT_INFO.SECTION FROM
                BOOK_INFO, STUDENT_INFO WHERE BOOK_INFO.BOOK_ID = STUDENT_INFO.BOOK_ID"""
                cur.execute(query2)
                records = cur.fetchall()
                print("BOOK RETURNED"+"\n")
                print("BOOKS YET NOT RETURNED:-\n")
                for i in records:
                    print(i[0],i[1],i[2],i[3],i[4],i[5],i[6], sep = "\t\t\t")
        if check == 0: 
           print("WRONG ID!")
    elif choice == 8:
         print("BYE!"+host_name)
         break
#end of program code
                    
            
            
