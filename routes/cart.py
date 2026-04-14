from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from app import db
from models import Book, CartItem, Order, OrderItem

cart_bp = Blueprint("cart", __name__)


@cart_bp.route("/cart")
@login_required
def view_cart():
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    total = sum(item.book.price * item.quantity for item in cart_items)
    return render_template("cart.html", cart_items=cart_items, total=total)


@cart_bp.route("/cart/add/<int:book_id>", methods=["POST"])
@login_required
def add_to_cart(book_id):
    book = Book.query.get_or_404(book_id)

    cart_item = CartItem.query.filter_by(user_id=current_user.id, book_id=book_id).first()
    if cart_item:
        cart_item.quantity += 1
    else:
        cart_item = CartItem(user_id=current_user.id, book_id=book_id, quantity=1)
        db.session.add(cart_item)

    db.session.commit()
    flash(f'"{book.title}" added to cart!', "success")
    return redirect(request.referrer or url_for("main.index"))


@cart_bp.route("/cart/remove/<int:item_id>", methods=["POST"])
@login_required
def remove_from_cart(item_id):
    cart_item = CartItem.query.get_or_404(item_id)
    if cart_item.user_id != current_user.id:
        flash("Unauthorized.", "danger")
        return redirect(url_for("cart.view_cart"))

    db.session.delete(cart_item)
    db.session.commit()
    flash("Item removed from cart.", "info")
    return redirect(url_for("cart.view_cart"))


@cart_bp.route("/cart/update/<int:item_id>", methods=["POST"])
@login_required
def update_cart(item_id):
    cart_item = CartItem.query.get_or_404(item_id)
    if cart_item.user_id != current_user.id:
        flash("Unauthorized.", "danger")
        return redirect(url_for("cart.view_cart"))

    quantity = request.form.get("quantity", 1, type=int)
    if quantity < 1:
        db.session.delete(cart_item)
    else:
        cart_item.quantity = quantity

    db.session.commit()
    return redirect(url_for("cart.view_cart"))


@cart_bp.route("/checkout", methods=["POST"])
@login_required
def checkout():
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()

    if not cart_items:
        flash("Your cart is empty.", "warning")
        return redirect(url_for("cart.view_cart"))

    total = sum(item.book.price * item.quantity for item in cart_items)

    order = Order(user_id=current_user.id, total=total, status="confirmed")
    db.session.add(order)
    db.session.flush()

    for item in cart_items:
        order_item = OrderItem(
            order_id=order.id,
            book_id=item.book_id,
            quantity=item.quantity,
            price=item.book.price
        )
        db.session.add(order_item)
        # Reduce stock
        item.book.stock = max(0, item.book.stock - item.quantity)
        db.session.delete(item)

    db.session.commit()
    flash(f"Order #{order.id} placed successfully!", "success")
    return redirect(url_for("cart.orders"))


@cart_bp.route("/orders")
@login_required
def orders():
    user_orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all()
    return render_template("orders.html", orders=user_orders)
