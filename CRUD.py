# TRY AND EXCEPT CONCEPT
#Projesct - CRUD Operaters

from pathlib import Path
import os ### OPERATING SYSTEM

try:
    def readfileandfolder():
        try:
            p = Path('')
            items = list(p.rglob('*'))
            for index , file in enumerate(items):
                print(f'{index+1} - {file}')
        except Exception as e:
            print(e)
    def create_file():
        try:
            readfileandfolder()
            #C:\Users\ANSH\OneDrive\Desktop\File Handling\hello.txt
            file_name = input("Enter the name of your file :- ")
            p = Path(file_name)
            if p.exists():
                print('File Already Exists')
            else:
                with open(file_name,'w') as file:
                    content = input('Enter your file content: ')
                    file.write(content)
                    print('File Added')
        except Exception as e:
            print(e)

    def read_file():
        try:
            readfileandfolder()
            file_name = input('Enter name of your file:')
            p = Path(file_name)
            if p.exists():
                with open(file_name, 'r') as file:
                    print(file.read())
            else:
                print('File Not Found')
        except Exception as e:
            print(e)

    def update_file():
        try:
            readfileandfolder()
            #C:\Users\ANSH\OneDrive\Desktop\File Handling\hello.txt
            file_name = input("Enter the name of your file :- ")
            p = Path(file_name)
            if p.exists():
                print("Press 1 to overwrite the content")
                print("Press 2 to append new content")

                option=int(input("Enter your choice for updating your file:"))
                if option==1:
                    with open(file_name,"w") as file:
                        content=input("Enter your content:")
                        file.write(content)
                        print("CONTENT CHANGED")
                if option==2:
                    with open(file_name,"a") as file:
                        content=input("Enter your content:")
                        file.write(content)
                        print("CONTENT CHANGED")
                else:
                    print("INVALID INPUT")
        except Exception as e:
            print(e)

    def delete_file():
        try:
            readfileandfolder()
            #C:\Users\ANSH\OneDrive\Desktop\File Handling\hello.txt
            file_name = input("Enter the name of your file :- ")
            p = Path(file_name)
            if p.exists():
                os.remove(p)### OS IS REMOVING PATH OF THAT FILE COMPLETELY FROM THE SYSTEM
                print("FILE DELETED")
            else:
                print("FILE DOES NOT EXIST!!!!")
        except Exception as e:
            print(e)

    def rename_file():
        readfileandfolder()
        file_name=input("Enter your file name:")
        p=Path(file_name)
        if p.exists():
            new_file=input("Enter new name of your file:")
            p.rename(new_file)
            print("FILE RENAMED")
    
    def create_folder():
        readfileandfolder()
        folder_name=input("Enter name of your folder:")
        p=Path(folder_name)
        if p.exists():
            print("FOLDER ALREADY EXISTS !!!!!!!")
    
        else:
            p.mkdir(folder_name)
            print("FOLDER CREATED !!")
    
    def delete_folder():
        readfileandfolder()
        folder_name=input("Enter name of your folder:")
        p=Path(folder_name)
        if p.exists():
            print("FOLDER ALREADY EXIST !!!!")
        else:
            p.rmdir(folder_name)
            print("FOLDER DELETED!!!")


    while True:
        print("press 1 for creating a file:")
        print("press 2 for reading a file:")
        print("press 3 for updating a file:")
        print("press 4 for deleting a file:")
        print("Press 5 for rename your file:")
        print("Press 0 for exit the program:")
        

        option = int(input("Enter your choice :- "))
        if option ==1:
            create_file()
            
        if option ==2:
            read_file()

        if option ==3:
            update_file()

        if option ==4:
            delete_file()
        
        if option == 5:
            rename_file()
        
        if option==6:
            delete_folder()
        
        if option ==7:
            create_folder()

        if option ==0:
            print("THANK YOU ")
            break
except Exception as e:
    print(e)

print()





