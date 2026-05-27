import flask
from Book_Class import Book, ISBN_UNIQUE_ERROR, BOOK_NOT_FOUND
app = flask.Flask(__name__)
app.secret_key = b'_5#y2L"F4Q8z\n\xec]/'

@app.route('/')
def index ():
    return flask.render_template('index.html')

@app.route('/about')
def about ():
    return flask.render_template('about.html', greeting = 'Welcome')

@app.route('/newbook', methods = ['GET', 'POST'])
def newbook ():
    if flask.request.method == 'POST':
        data = dict(flask.request.form)
        try:
            Book(int(data['isbn']), data['title'], data['author'],
                int(data['price']),int(data['pages']))
        except(ISBN_UNIQUE_ERROR):
            return flask.render_template('error.html', error_text = 'ISBN must be unique!', source='newbook')

        return flask.redirect('/bookslist')
    return flask.render_template('newbook.html')

@app.route('/bookslist')
def bookslist ():
    return flask.render_template('bookslist.html', allbooks = Book.bookslist())

@app.route('/delete', methods = ['GET', 'POST'])
def delete():
    if flask.request.method == 'POST':
        id = dict(flask.request.form)
        bookid = id['isbn']
        try:
            Book.delete(int(bookid))
        except(BOOK_NOT_FOUND):
            return flask.render_template('error.html', error_text = 'This book ISBN is not exist!', source = 'delete')

        return flask.redirect('/bookslist')
    return flask.render_template('delete.html')

@app.route('/find', methods = ['GET', 'POST'])
def find():
    if flask.request.method == 'POST':
        data = dict(flask.request.form)
        flask.session['data'] = data
        try:
            return flask.render_template('finded.html', book = Book.find(int(data['isbn'])))
        except(BOOK_NOT_FOUND):
            return flask.render_template('error.html', error_text = 'This book ISBN is not exist!', source = 'find')
    return flask.render_template('find.html')

@app.route('/update', methods = ['GET', 'POST'])
def update():
    data = flask.session.get('data')
    if flask.request.method == 'POST':
        edit = dict(flask.request.form)
        try:
            Book.update(int(data['isbn']), edit)
        except(ISBN_UNIQUE_ERROR):
            return flask.render_template('error.html', error_text = 'ISBN must be unique!', source = 'update')
        return flask.redirect('/bookslist')
    return flask.render_template('update.html', book = Book.find(int(data['isbn'])))
app.run(debug=True)