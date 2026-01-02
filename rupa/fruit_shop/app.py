from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    fruits = [
        {"name": "Apple", "price": "2.50", "image": "apple.png"},
        {"name": "Banana", "price": "1.20", "image": "banana.png"},
        {"name": "Orange", "price": "3.00", "image": "orange.png"},
        {"name": "Strawberry", "price": "4.50", "image": "strawberry.png"}
    ]
    return render_template('index.html', fruits=fruits)

if __name__ == '__main__':
    app.run(debug=True)
