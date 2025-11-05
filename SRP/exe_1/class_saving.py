from SRP.exe_1.class_book import Book
class Saving(Book):
    @staticmethod
    def add_to_file(book ,file_name):
        with open (f"SRP/exe_1/{file_name}.txt" ,"a") as f:
            f.write(book.content)

    @staticmethod
    def write_to_file(file_name ,txt):
        with open(file_name ,"w") as j:
            j.write(txt)





