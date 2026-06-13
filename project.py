from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, func#, sessionmaker, relationship, declarative_base
from sqlalchemy.orm import sessionmaker, relationship, declarative_base

engine = create_engine('sqlite:///library.db', echo=True)
print(engine)

Base = declarative_base()

class Author(Base):
    __tablename__ = 'authors'
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    birth_year = Column(Integer)
    
    books = relationship('Book', back_populates='author')

class Book(Base):
    __tablename__ = 'books'
    
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    year = Column(Integer)
    author_id = Column(Integer, ForeignKey('authors.id'))
    
    author = relationship('Author', back_populates='books')

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

# Добавьте 3 авторов и 5 книг
author1 = Author(name='Лев Толстой', birth_year=1828)
author2 = Author(name='Фёдор Достоевский', birth_year=1821)
author3 = Author(name='Антон Чехов', birth_year=1860)

session.add_all([author1, author2, author3])
session.commit()

book1 = Book(title='Война и мир', year=1869, author_id=author1.id)
book2 = Book(title='Анна Каренина', year=1877, author_id=author1.id)
book3 = Book(title='Преступление и наказание', year=1866, author_id=author2.id)
book4 = Book(title='Идиот', year=1868, author_id=author2.id)
book5 = Book(title='Вишнёвый сад', year=1904, author_id=author3.id)

session.add_all([book1, book2, book3, book4, book5])
session.commit()

# Выведите имена всех авторов
authors = session.query(Author).all()
for author in authors:
    print(f"Автор: {author.name}")

# Измените имя одного автора
author_to_update = session.query(Author).filter_by(name='Лев Толстой').first()
if author_to_update:
    author_to_update.name = 'Лев Николаевич Толстой'
    session.commit()
    print(f"Имя изменено на: {author_to_update.name}")

# Удалите одну книгу
book_to_delete = session.query(Book).filter_by(title='Идиот').first()
if book_to_delete:
    session.delete(book_to_delete)
    session.commit()
    print(f"Книга '{book_to_delete.title}' удалена")

# Все книги, отсортированные по году (от новых к старым)
books_by_year = session.query(Book).order_by(Book.year.desc()).all()
for book in books_by_year:
    print(f"{book.title} - {book.year}")

# Книги, изданные после 1950 года
books_after_1950 = session.query(Book).filter(Book.year > 1950).all()
if books_after_1950:
    for book in books_after_1950:
        print(f"{book.title} - {book.year}")
else:
    print("Нет книг, изданных после 1950 года")

# Автор по конкретному имени
author_specific = session.query(Author).filter_by(name='Антон Чехов').first()
if author_specific:
    print(f"Найден автор: {author_specific.name}, год рождения: {author_specific.birth_year}")
else:
    print("Автор не найден")

# Количество книг через func.count()
book_count = session.query(func.count(Book.id)).scalar()
print(f"Всего книг в библиотеке: {book_count}")

# Первые 3 книги в алфавитном порядке
first_three_books = session.query(Book).order_by(Book.title).limit(3).all()
for book in first_three_books:
    print(f"{book.title} ({book.year})")

session.close()