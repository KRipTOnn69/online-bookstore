from functools import wraps

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from app import db
from models import Book, Order

admin_bp = Blueprint("admin", __name__)


def admin_required(f):
    @wraps(f)
    @login_required
    def decorated(*args, **kwargs):
        if not current_user.is_admin:
            flash("Admin access required.", "danger")
            return redirect(url_for("main.index"))
        return f(*args, **kwargs)
    return decorated


@admin_bp.route("/")
@admin_required
def dashboard():
    total_books = Book.query.count()
    total_orders = Order.query.count()
    recent_orders = Order.query.order_by(Order.created_at.desc()).limit(5).all()
    return render_template("admin/dashboard.html",
                           total_books=total_books,
                           total_orders=total_orders,
                           recent_orders=recent_orders)


@admin_bp.route("/books")
@admin_required
def books():
    all_books = Book.query.order_by(Book.created_at.desc()).all()
    return render_template("admin/books.html", books=all_books)


@admin_bp.route("/books/add", methods=["GET", "POST"])
@admin_required
def add_book():
    if request.method == "POST":
        book = Book(
            title=request.form["title"],
            author=request.form["author"],
            description=request.form.get("description", ""),
            price=float(request.form["price"]),
            image_url=request.form.get("image_url") or "https://via.placeholder.com/200x300?text=No+Cover",
            category=request.form.get("category", ""),
            stock=int(request.form.get("stock", 0))
        )
        db.session.add(book)
        db.session.commit()
        flash(f'"{book.title}" added successfully!', "success")
        return redirect(url_for("admin.books"))

    return render_template("admin/book_form.html", book=None)


@admin_bp.route("/books/edit/<int:book_id>", methods=["GET", "POST"])
@admin_required
def edit_book(book_id):
    book = Book.query.get_or_404(book_id)

    if request.method == "POST":
        book.title = request.form["title"]
        book.author = request.form["author"]
        book.description = request.form.get("description", "")
        book.price = float(request.form["price"])
        book.image_url = request.form.get("image_url") or book.image_url
        book.category = request.form.get("category", "")
        book.stock = int(request.form.get("stock", 0))
        db.session.commit()
        flash(f'"{book.title}" updated!', "success")
        return redirect(url_for("admin.books"))

    return render_template("admin/book_form.html", book=book)


@admin_bp.route("/books/delete/<int:book_id>", methods=["POST"])
@admin_required
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()
    flash(f'"{book.title}" deleted.', "info")
    return redirect(url_for("admin.books"))


@admin_bp.route("/orders")
@admin_required
def orders():
    all_orders = Order.query.order_by(Order.created_at.desc()).all()
    return render_template("admin/orders.html", orders=all_orders)
