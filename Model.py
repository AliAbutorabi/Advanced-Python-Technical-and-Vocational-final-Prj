#_____________Mongo Data Base_____________
#_____________Mongo Data Base_____________
#_____________Mongo Data Base_____________

import pymongo

class ISBN_UNIQUE_ERROR (Exception):
    pass
class BOOK_NOT_FOUND (Exception):
    pass


def insert(dict):
    if check(list(dict.values())[0]) == False:
        raise ISBN_UNIQUE_ERROR
    books_collection.insert_one(dict)

def check(isbn):
    print (isbn)
    if len(list(books_collection.find({'isbn': isbn}))) != 0:
        return False

def find (isbn):
    try:
        book = tuple(list(books_collection.find({'isbn': isbn}, {}))[0].values())
    except(IndexError):
        raise BOOK_NOT_FOUND
    return book

def bookslist ():
    books = tuple(books_collection.find())
    allbooks = []
    for i in books:
        allbooks.append(tuple(i.values()))
    return allbooks

def delete (isbn):
    try:
        tuple(list(books_collection.find({'isbn': isbn}, {}))[0].values())
    except(IndexError):
        raise BOOK_NOT_FOUND
    books_collection.delete_one({'isbn': isbn})

def update(isbn, data):
    if isbn == int(data['isbn']):
        # try:
            books_collection.update_one({'isbn': isbn},
                            {'$set':{"isbn": int(data['isbn']),"title": data['title'],
                            "author": data['author'], "price": int(data['price']), "pages": int(data['pages'])}})
        # except(IndexError):
        #     raise BOOK_NOT_FOUND
    elif check(int(data['isbn'])) == False:
            raise ISBN_UNIQUE_ERROR
    else:
            books_collection.update_one({'isbn': isbn},
                    {'$set':{"isbn": int(data['isbn']),"title": data['title'],
                    "author": data['author'], "price": int(data['price']), "pages": int(data['pages'])}})

# _____________________________Main________________________________
    
database = pymongo.MongoClient('mongodb://127.0.0.1:27017')
books = database ['books']
books_collection = books['books_collection']