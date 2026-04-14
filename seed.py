"""Seed the database with sample books and an admin user."""
from app import create_app, db
from models import Book, User

app = create_app()

SAMPLE_BOOKS = [
    {"title": "To Kill a Mockingbird", "author": "Harper Lee", "price": 350, "stock": 25,
     "category": "Fiction",
     "description": "A classic of modern American literature about racial injustice in the Deep South. Through the eyes of young Scout Finch, Harper Lee explores themes of morality, compassion, and courage in 1930s Alabama.",
     "image_url": "https://covers.openlibrary.org/b/isbn/9780061120084-L.jpg"},
    {"title": "1984", "author": "George Orwell", "price": 299, "stock": 30,
     "category": "Fiction",
     "description": "A dystopian novel set in a totalitarian society ruled by Big Brother. Orwell's chilling vision of surveillance and propaganda remains strikingly relevant today.",
     "image_url": "https://covers.openlibrary.org/b/isbn/9780451524935-L.jpg"},
    {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "price": 275, "stock": 20,
     "category": "Fiction",
     "description": "A story of wealth, love, and the American Dream in the Jazz Age. Jay Gatsby's lavish parties and mysterious past form the backdrop of this literary masterpiece.",
     "image_url": "https://covers.openlibrary.org/b/isbn/9780743273565-L.jpg"},
    {"title": "Pride and Prejudice", "author": "Jane Austen", "price": 250, "stock": 15,
     "category": "Fiction",
     "description": "A romantic novel about the Bennet family and the proud Mr. Darcy. Jane Austen's wit and social commentary shine through every page of this beloved classic.",
     "image_url": "https://covers.openlibrary.org/b/isbn/9780141439518-L.jpg"},
    {"title": "The Catcher in the Rye", "author": "J.D. Salinger", "price": 325, "stock": 18,
     "category": "Fiction",
     "description": "A story about teenage alienation and loss of innocence. Holden Caulfield's narrative voice has captivated readers for generations.",
     "image_url": "https://covers.openlibrary.org/b/isbn/9780316769488-L.jpg"},
    {"title": "Introduction to Algorithms", "author": "Thomas H. Cormen", "price": 4500, "stock": 10,
     "category": "Computer Science",
     "description": "The comprehensive textbook on algorithms, widely used in universities worldwide. Covers sorting, graph algorithms, dynamic programming, and more.",
     "image_url": "https://covers.openlibrary.org/b/isbn/9780262033848-L.jpg"},
    {"title": "Clean Code", "author": "Robert C. Martin", "price": 2800, "stock": 12,
     "category": "Computer Science",
     "description": "A handbook of agile software craftsmanship. Learn to write clean, maintainable, and efficient code with practical examples and best practices.",
     "image_url": "https://covers.openlibrary.org/b/isbn/9780132350884-L.jpg"},
    {"title": "A Brief History of Time", "author": "Stephen Hawking", "price": 499, "stock": 20,
     "category": "Science",
     "description": "Exploring the nature of time, black holes, and the origin of the universe. Stephen Hawking makes complex physics accessible to everyday readers.",
     "image_url": "https://covers.openlibrary.org/b/isbn/9780553380163-L.jpg"},
    {"title": "Sapiens", "author": "Yuval Noah Harari", "price": 599, "stock": 22,
     "category": "History",
     "description": "A brief history of humankind from the Stone Age to the present. Harari takes readers on a sweeping journey through human evolution, culture, and civilization.",
     "image_url": "https://covers.openlibrary.org/b/isbn/9780062316097-L.jpg"},
    {"title": "The Art of War", "author": "Sun Tzu", "price": 199, "stock": 35,
     "category": "Philosophy",
     "description": "An ancient Chinese military treatise on strategy and tactics. Its timeless principles are applied in business, politics, and everyday life.",
     "image_url": "https://covers.openlibrary.org/b/isbn/9781599869773-L.jpg"},
    {"title": "Harry Potter and the Sorcerer's Stone", "author": "J.K. Rowling", "price": 450, "stock": 40,
     "category": "Fantasy",
     "description": "The first book in the Harry Potter series about a boy wizard who discovers he is famous in the magical world. A tale of friendship, bravery, and magic.",
     "image_url": "https://covers.openlibrary.org/b/isbn/9780590353427-L.jpg"},
    {"title": "The Hobbit", "author": "J.R.R. Tolkien", "price": 399, "stock": 28,
     "category": "Fantasy",
     "description": "A fantasy adventure about Bilbo Baggins and his unexpected journey with a company of dwarves to reclaim their homeland from the dragon Smaug.",
     "image_url": "https://covers.openlibrary.org/b/isbn/9780547928227-L.jpg"},
]

with app.app_context():
    # Create admin user
    admin = User.query.filter_by(username="admin").first()
    if not admin:
        admin = User(username="admin", email="admin@bookstore.com", is_admin=True)
        admin.set_password("admin123")
        db.session.add(admin)
        print("Admin user created (username: admin, password: admin123)")

    # Create sample user
    user = User.query.filter_by(username="student").first()
    if not user:
        user = User(username="student", email="student@example.com")
        user.set_password("student123")
        db.session.add(user)
        print("Sample user created (username: student, password: student123)")

    # Delete existing data and re-seed with updated data
    from models import CartItem, OrderItem, Order
    OrderItem.query.delete()
    Order.query.delete()
    CartItem.query.delete()
    Book.query.delete()
    for book_data in SAMPLE_BOOKS:
        book = Book(**book_data)
        db.session.add(book)
    print(f"Added {len(SAMPLE_BOOKS)} sample books with covers and INR prices")

    db.session.commit()
    print("Database seeded successfully!")
