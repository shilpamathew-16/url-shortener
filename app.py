from flask import Flask, render_template, request, redirect, url_for, flash
import string
import random

app = Flask(__name__)
app.secret_key = "supersecretkey"

# In-memory storage for URLs: {short_code: original_url}
url_store = {}

def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    while True:
        code = ''.join(random.choices(chars, k=length))
        if code not in url_store:
            return code

@app.route('/', methods=['GET', 'POST'])
def index():
    short_url = None
    if request.method == 'POST':
        original_url = request.form.get('original_url')
        if not original_url or not original_url.startswith(('http://', 'https://')):
            flash('Please enter a valid URL (must start with http:// or https://)', 'danger')
            return render_template('index.html')
        code = generate_short_code()
        url_store[code] = original_url
        short_url = request.host_url + code
    return render_template('index.html', short_url=short_url)

@app.route('/<short_code>')
def redirect_short_url(short_code):
    original_url = url_store.get(short_code)
    if original_url:
        return redirect(original_url)
    else:
        flash('Invalid short URL!', 'danger')
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)