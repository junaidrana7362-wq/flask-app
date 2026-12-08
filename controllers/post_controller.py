from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from models import post

post_bp = Blueprint("posts", __name__)


@post_bp.route("/posts")
def index():
    return render_template("index.html", posts=post.list_posts())


@post_bp.route("/posts/<int:post_id>")
def show(post_id):
    found = post.get_post(post_id)
    if found is None:
        abort(404)
    return render_template("show.html", post=found)


@post_bp.route("/posts/new", methods=["GET", "POST"])
def new():
    if request.method == "POST":
        title = request.form["title"].strip()
        body = request.form["body"].strip()
        if not title or not body:
            flash("Title and body are required.", "error")
            return render_template("form.html", post=None, title=title, body=body)
        new_id = post.create_post(title, body)
        flash("Post created.", "success")
        return redirect(url_for("posts.show", post_id=new_id))
    return render_template("form.html", post=None, title="", body="")


@post_bp.route("/posts/<int:post_id>/edit", methods=["GET", "POST"])
def edit(post_id):
    found = post.get_post(post_id)
    if found is None:
        abort(404)
    if request.method == "POST":
        title = request.form["title"].strip()
        body = request.form["body"].strip()
        if not title or not body:
            flash("Title and body are required.", "error")
            return render_template("form.html", post=found, title=title, body=body)
        post.update_post(post_id, title, body)
        flash("Post updated.", "success")
        return redirect(url_for("posts.show", post_id=post_id))
    return render_template("form.html", post=found, title=found["title"], body=found["body"])


@post_bp.route("/posts/<int:post_id>/delete", methods=["POST"])
def delete(post_id):
    if post.get_post(post_id) is None:
        abort(404)
    post.delete_post(post_id)
    flash("Post deleted.", "success")
    return redirect(url_for("posts.index"))
