from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from datetime import datetime
import json
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Ścieżka do pliku z postami
POSTS_FILE = 'posts.json'

def load_posts():
    """Ładuje posty z pliku JSON"""
    if os.path.exists(POSTS_FILE):
        with open(POSTS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_posts(posts):
    """Zapisuje posty do pliku JSON"""
    with open(POSTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(posts, f, ensure_ascii=False, indent=2)

def get_post_by_id(posts, post_id):
    """Znajduje post po ID"""
    for post in posts:
        if post['id'] == int(post_id):
            return post
    return None

@app.route('/')
def index():
    """Strona główna - lista wszystkich postów"""
    posts = load_posts()
    # Sortuj po dacie (najnowsze pierwsze)
    posts.sort(key=lambda x: x['date'], reverse=True)
    return render_template('index.html', posts=posts)

@app.route('/post/<int:post_id>')
def post_detail(post_id):
    """Szczegóły pojedynczego posta"""
    posts = load_posts()
    post = get_post_by_id(posts, post_id)
    if not post:
        flash('Post nie został znaleziony.', 'error')
        return redirect(url_for('index'))
    return render_template('post_detail.html', post=post)

@app.route('/create', methods=['GET', 'POST'])
def create_post():
    """Tworzenie nowego posta"""
    if request.method == 'POST':
        posts = load_posts()
        
        # Generuj nowe ID
        new_id = max([p['id'] for p in posts], default=0) + 1
        
        new_post = {
            'id': new_id,
            'title': request.form['title'],
            'content': request.form['content'],
            'author': request.form.get('author', 'Anonimowy'),
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'tags': [tag.strip() for tag in request.form.get('tags', '').split(',') if tag.strip()]
        }
        
        posts.append(new_post)
        save_posts(posts)
        flash('Post został utworzony pomyślnie!', 'success')
        return redirect(url_for('post_detail', post_id=new_id))
    
    return render_template('create_post.html')

@app.route('/edit/<int:post_id>', methods=['GET', 'POST'])
def edit_post(post_id):
    """Edycja istniejącego posta"""
    posts = load_posts()
    post = get_post_by_id(posts, post_id)
    
    if not post:
        flash('Post nie został znaleziony.', 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        post['title'] = request.form['title']
        post['content'] = request.form['content']
        post['author'] = request.form.get('author', post.get('author', 'Anonimowy'))
        post['date'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        post['tags'] = [tag.strip() for tag in request.form.get('tags', '').split(',') if tag.strip()]
        
        save_posts(posts)
        flash('Post został zaktualizowany pomyślnie!', 'success')
        return redirect(url_for('post_detail', post_id=post_id))
    
    # Pre-wypełnij formularz tagami jako string
    post['tags_str'] = ', '.join(post.get('tags', []))
    return render_template('edit_post.html', post=post)

@app.route('/delete/<int:post_id>', methods=['POST'])
def delete_post(post_id):
    """Usunięcie posta"""
    posts = load_posts()
    post = get_post_by_id(posts, post_id)
    
    if not post:
        flash('Post nie został znaleziony.', 'error')
        return redirect(url_for('index'))
    
    posts = [p for p in posts if p['id'] != post_id]
    save_posts(posts)
    flash('Post został usunięty pomyślnie!', 'success')
    return redirect(url_for('index'))

@app.route('/about')
def about():
    """Strona o blogu"""
    return render_template('about.html')

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

