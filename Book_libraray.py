import sys


book_library=[]
wish_list=[]

first_book=input("Enter your own book : \n")
if first_book :
    book_library.append(first_book)
else :
    print("you forgot to enter the book")

second_book=input("enter the name of another book you own or (press enter to skip) \n")
if second_book :
    book_library.append(second_book)
print(f"your library {book_library}")

# wish list
first_wish_book=input("Enter the name of a book that you wish to have in the future : \n")
if first_wish_book:
    wish_list.append(first_book)
else :
    print("you forgot to Enter the name of a book that you wish to have in the future  ")
sys.exit()
second_wish_book=input("Enter another name of a book that you wish to have in the future or(press enter to skip) \n")
if second_wish_book :
    wish_list.append(second_book)

print(f"your wish list : {wish_list}")
new_book=input("enter the name of the book from your wish lists you have bought")

if new_book in wish_list :
    wish_list.remove(first_wish_book)
else:
    print("you forgot toenter the name of the book from your wish lists you have bought")
sys.exit()
print(f'update library{book_library}')
print(f"update wish list {wish_list}")

donations_book=input("enter a name of your library you wish donation or press enter to skip")
if donations_book in book_library :
    book_library.remove(donations_book)
print(f' library update after donation {book_library}')
print(f" wish list update {wish_list}")










