
class Library :

    def __init__(self):
        self.books = []
        self.studentmember = []
        self.teachermembers = []
    
    def show_book_id(self,book_id):
        found = False
        for book in self.books:
            if(book.book_id == book_id) :
                found = True
                print("Book id : " , book.book_id)
                print(" Author : ",book.author)
                print("Book Title : ",book.title)
        if(found == False):
            print("\nBook not found ! ")        

    def add_book(self, book) :
        self.books.append(book)
        print()
        print("Book Added Sucessfully ! ")

    def show_all_books(self):
        for book in self.books :
            book.show_details()
            print("------------")
            

    def register_Student_member(self,member) :
        self.studentmember.append(member)
        print()
        print("Student Member Added Sucessfully ! ")

    def register_Teacher_member(self,member) :
        self.teachermembers.append(member)
        print()
        print("Teacher Member Added Sucessfully ! ") 
        

    def show_all_Student_member(self):
        print("Student Members : \n")
        for mem in self.studentmember :
            mem.show_member()
            print("------------")      

    def check_duplicate(self,book_id):
        bookfound = False
        for book in self.books :
            if(book.book_id == book_id):
                return True
        if(bookfound ==  False):
            return False   
        
    def check_student_duplicate(self,student_id):
        for student in self.studentmember:
            if(student.member_id == student_id):
                return True     
        return False  

    def check_teacher_duplicate(self,teacher_id):
        for teacher in self.teachermembers:
            if(teacher.member_id == teacher_id):
                return True     
        return False  

    def show_all_teacher_members(self):
        print("\nTeacher Members :")
        for mem in self.teachermembers :
            mem.show_member()
            print("------------")


    def show_all_members(self):
        print("\nStudent Members : ")
        for mem in self.studentmember :
            mem.show_member()
            print("------------") 

        print("\nTeacher Members : ")
        for mem in self.teachermembers :
            mem.show_member()
            print("------------")

    def borrowbookstu(self,id , student_id) :
        bookfound = False
        studentfound = False
        for book in self.books :
            if(book.book_id == id):
                bookfound = True
                book_avaiable = book.book_avail()
                if(book_avaiable == True) :
                    for student in self.studentmember :
                        if(student.member_id == student_id):
                            studentfound = True
                            if(len(student.borrowed_books) < 3 ) :
                                student.borrowed_books.append(book.title)
                                book._available = False
                                print("\nBook Borrowed Sucessfully !")
                            else:
                                print("\nlimit for borrowing Books Excceded ! ")    
                    if(studentfound ==  False):
                        print()
                        print("Student Not Found ! ")
                else:
                    print("\nBook is Already Borrowed ! ")        
        if(bookfound == False):
            print("Book Not Found !")   

    def returnbookstu(self , id , student_id):
        bookfound = False
        studentfound = False
        for book in self.books :
            if(book.book_id == id ):
                bookfound = True
                bookavl = book.book_avail()
                if(bookavl == False):
                    for student in self.studentmember :
                        if(student.member_id == student_id):
                            studentfound = True
                            if(book.title in student.borrowed_books) :
                                student.borrowed_books.remove(book.title)
                                book._available = True
                                print("\nBook Returned Sucessfully ! ")
                            else :
                                print("\nStudent did not borrow this book")    
                    if(studentfound == False) :
                        print("\nStudent Not Found ! ")        
        if(bookfound == False) :
            print("\nBook Not Found !")

    def borrowbooktea(self,id , teacher_id) :
        bookfound = False
        teacherfound = False
        for book in self.books :
            if(book.book_id == id):
                bookfound = True
                book_avaiable = book.book_avail()
                if(book_avaiable == True) :
                    for teacher in self.teachermembers :
                        if(teacher.member_id == teacher_id):
                            teacherfound = True
                            if(len(teacher.borrowed_books) < 10 ) :
                                teacher.borrowed_books.append(book.title)
                                book._available = False
                                print("\nBook Borrowed Sucessfully !")
                            else:
                                print("\nlimit for borrowing Books Excceded ! ")    
                    if(teacherfound ==  False):
                        print("\nTeacher Not Found ! ")
                else:
                    print("\nBook is Already Borrowed ! ")        
        if(bookfound == False):
            print("\nBook Not Found")   

    def returnbooktea(self , id , teacher_id):
        bookfound = False
        teacherfound = False
        for book in self.books :
            if(book.book_id == id ):
                bookfound = True
                bookavl = book.book_avail()
                if(bookavl == False):
                    for teacher in self.teachermembers :
                        if(teacher.member_id == teacher_id):
                            teacherfound = True
                            if(book.title in teacher.borrowed_books) :
                                teacher.borrowed_books.remove(book.title)
                                book._available = True
                                print("\nBook Returned Sucessfully ! ")
                            else :
                                print("\nTeacher did not borrow this book")    
                    if(teacherfound == False) :
                        print("Teacher Not Found ! ")        
        if(bookfound == False) :
            print("\nBook Not Found !")        

library = Library()           

class Book :
    def __init__(self , book_id , title , author , available ):
        self.book_id = book_id
        self.title = title
        self.author = author
        self._available = available

    def show_details(self):
        print("\nBook id : " , self.book_id)
        print("Author : ",self.author)
        print("Book Title : ",self.title)
        print("Book Availability : ",self._available)

    def book_avail(self)    :
        if(self._available is True):
            return True
        else :
            return False
        
    def return_book_title(self):
        return self.title    


class LibraryUser():
    def __init__(self ,name , member_id ,borrowed_books,type):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = borrowed_books
        self.type = type

    def show_member(self):
        print("\nMember Name  : ",self.name)
        print("Member id   : ",self.member_id)
        print("Borrowed Books : ",self.borrowed_books)
        print("Member type : ",self.type)

class StudentMember(LibraryUser) :

    def __init__(self, name, member_id, borrowed_books,type):
        super().__init__(name, member_id, borrowed_books,type)

class TeacherMember(LibraryUser) :

    def __init__(self, name, member_id, borrowed_books,type):
        super().__init__(name, member_id, borrowed_books,type)

def main_menu():
    while True:

        print("\n==========================")
        print(" LIBRARY MANAGEMENT SYSTEM")
        print("==========================")
        print("1. Add Book")
        print("2. Register Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Show Books")
        print("6. Show book by id")
        print("7. Show Students ")
        print("8. Show Teacher ")
        print("9. Show All Members")
        print("10. Exit")
        print("==========================")

        choice = input("Enter Choice: ")

        if choice == "1":

            book_id = int(input("Enter Book id : "))
            res_book_dup = library.check_duplicate(book_id)
            if res_book_dup :
                print()
                print("Book ID Already Exisits")
            else :

                title = input("Enter Title : ")
                author = input("Enter Author name : ")
                available = input("Available (True/False): ")

                if available == "True":
                    available = True
                else:
                    available = False

                b1 = Book(book_id,title,author,available)
                library.add_book(b1)

        elif choice == "2":

            name = input("Enter Member name : ")
            member_id = int(input("Enter member id : "))

            print("1. Add As a student : ")
            print("2. Add as a Teacher : ")
            print()
            choice = int(input("Enter Your choice : "))
            if(choice == 1):
                stu_dup = library.check_student_duplicate(member_id)
                if stu_dup :
                    print()
                    print("Student for this id student already exsists ! ")
                else:
                    s1 = StudentMember(name,member_id,[],"Student")
                    library.register_Student_member(s1)   
            elif(choice == 2 ):
                teacher_dup = library.check_teacher_duplicate(member_id)
                if teacher_dup : 
                    print()
                    print("Teacher Already Exsists For this ID ! ")
                else :
                    t1  = TeacherMember(name,member_id,[],"Teacher") 
                    library.register_Teacher_member(t1)     
            else:
                print("Invalid choice ! ")    

        elif choice == "3":

            print("1. Borrow Book as a Student")
            print("2. Borrow book as a Teacher")
            choice = int(input("Enter Your Choice : "))
            if(choice == 1):

                library.show_all_books()
                id = int(input("Enter id of Book You want to Borrow : "))
                student_id = int(input("Enter Your Student Id "))
                library.borrowbookstu(id,student_id)

            elif(choice == 2):

                library.show_all_books()
                id = int(input("Enter id of Book You want to Borrow : "))
                teacher_id = int(input("Enter Your Teacher Id "))
                library.borrowbooktea(id,teacher_id)


        elif choice == "4":

            print("1. Return Book as a Student ")
            print("2. Return book as a Teacher ")
            choice = int(input("Enter Your Choice : "))
            if(choice == 1):

                id = int(input("Enter id of Book You want to Borrow : "))
                student_id = int(input("Enter Your Student Id "))
                library.returnbookstu(id,student_id)

            elif(choice == 2):

                id = int(input("Enter id of Book You want to Borrow : "))
                teacher_id = int(input("Enter Your Teacher Id : "))
                library.returnbooktea(id,teacher_id)

        elif choice == "5":

            library.show_all_books()

        elif choice == "6":

            val = int(input("Enter book id You want to search : "))
            library.show_book_id(val)

        elif choice == "7":

            library.show_all_Student_member()

        elif choice == "8":

            library.show_all_teacher_members()
            
        elif choice == "9":

            library.show_all_members()

        elif choice == "10":

            "ThankYou for using System ! "
            break    
        else:
            print("Invalid Choice")
main_menu()

