from flask import Flask, render_template, request, redirect, url_for
import json
import os
from datetime import datetime

app = Flask(__name__)

DB_FILE = os.path.join('db', 'posts.json')

def load_posts():
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, 'w') as f:
            json.dump([], f)
    with open(DB_FILE, 'r') as f:
        return json.load(f)

def save_posts(posts):
    with open(DB_FILE, 'w') as f:
        json.dump(posts, f, indent=2)

@app.route('/')
def index():
    posts = load_posts()
    return render_template('index.html', posts=posts)

@app.route('/post/<id>')
def post_view(id):
    posts = load_posts()
    post = next((p for p in posts if p['id'] == id), None)
    if post:
        return render_template('post.html', post=post)
    return "Post not found", 404

@app.route('/new', methods=['GET', 'POST'])
def new_post():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        if not (title and content):
            return "Title and content required", 400
        posts = load_posts()
        new_id = str(int(posts[0]['id']) + 1) if posts else '1'
        new_post = {
            "id": new_id,
            "title": title,
            "content": content,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        posts.insert(0, new_post)
        save_posts(posts)
        return redirect(url_for('index'))
    return render_template('new.html')

if __name__ == '__main__':
    app.run(debug=True)