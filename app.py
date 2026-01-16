from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Root@098",
    database="bookstore_db"
)
cursor = db.cursor()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        price = request.form['price']

        sql = "INSERT INTO books (title, author, price) VALUES (%s, %s, %s)"
        cursor.execute(sql, (title, author, price))
        db.commit()
        return redirect('/')

    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()
    return render_template('index.html', books=books)

if __name__ == '__main__':
    app.run(debug=True)
