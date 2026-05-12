from flask import Blueprint, render_template, redirect, url_for
from . import db
from .models import Post, Comment
from .forms import CommentForm

main = Blueprint('main', __name__)

@main.route('/')
def index():
    posts = Post.query.all()
    return render_template('index.html', posts=posts)

@main.route('/post/<int:post_id>', methods=['GET', 'POST'])
def post_detail(post_id):
    post = Post.query.get_or_404(post_id)
    form = CommentForm()
    if form.validate_on_submit():
        comment = Comment(body=form.body.data, post_id=post.id)
        db.session.add(comment)
        db.session.commit()
        return redirect(url_for('main.post_detail', post_id=post.id))
    return render_template('post.html', post=post, form=form)