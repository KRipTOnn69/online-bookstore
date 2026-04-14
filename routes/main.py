from flask import Blueprint, render_template, request

from models import Book

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    page = request.args.get("page", 1, type=int)
    category = request.args.get("category")
    search = request.args.get("search")

    query = Book.query

    if category:
        query = query.filter_by(category=category)

    if search:
        query = query.filter(
            Book.title.ilike(f"%{search}%") | Book.author.ilike(f"%{search}%")
        )

    books = query.order_by(Book.created_at.desc()).paginate(page=page, per_page=8)

    categories = db.session.query(Book.category).distinct().all()
    categories = [c[0] for c in categories if c[0]]

    return render_template("index.html", books=books, categories=categories,
                           current_category=category, search=search)


@main_bp.route("/book/<int:book_id>")
def book_detail(book_id):
    book = Book.query.get_or_404(book_id)
    return render_template("book_detail.html", book=book)


from app import db
