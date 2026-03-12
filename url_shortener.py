from flask import Flask, request, redirect
import random
import string

app = Flask(__name__)

url_database = {}

def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

@app.route('/shorten', methods=['POST'])
def shorten_url():
    long_url = request.form['url']
    short_code = generate_short_code()
    url_database[short_code] = long_url
    return f"Short URL: http://localhost:5000/{short_code}"

@app.route('/<short_code>')
def redirect_url(short_code):
    if short_code in url_database:
        return redirect(url_database[short_code])
    return "URL not found"

if __name__ == "__main__":
    app.run(debug=True)