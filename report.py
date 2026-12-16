"""Print a price report from books.json."""

import json
import sys
from pathlib import Path

BOOKS_FILE = Path(__file__).parent / "books.json"


def load_books(path):
    """Read the list of books from a JSON file."""
    return json.loads(path.read_text(encoding="utf-8"))


def average_price(books):
    """Return the average price. The list must not be empty."""
    return sum(book["price"] for book in books) / len(books)


def cheapest_book(books):
    """Return the book with the lowest price. The list must not be empty."""
    return min(books, key=lambda book: book["price"])


def count_five_star(books):
    """Return how many books have a rating of 5."""
    return sum(1 for book in books if book["rating"] == 5)


def group_by_category(books):
    """Return a dictionary of category name to the books in it."""
    groups = {}
    for book in books:
        groups.setdefault(book["category"], []).append(book)
    return groups


def format_report(books):
    """Return the whole report as text."""
    cheapest = cheapest_book(books)
    lines = [
        "Book price report",
        "=================",
        f"Number of books: {len(books)}",
        f"Average price:   £{average_price(books):.2f}",
        f"Cheapest book:   {cheapest['title']} (£{cheapest['price']:.2f})",
        f"5-star books:    {count_five_star(books)}",
        "",
        f"{'Category':<12}{'Books':>6}{'Average price':>16}",
    ]
    for category, group in group_by_category(books).items():
        price = f"£{average_price(group):.2f}"
        lines.append(f"{category:<12}{len(group):>6}{price:>16}")
    return "\n".join(lines)


def main():
    try:
        books = load_books(BOOKS_FILE)
    except FileNotFoundError:
        sys.exit(
            "books.json was not found. Put it in the same folder as report.py, "
            'or collect the data again (see "Collect the data again" in README.md).'
        )
    if not books:
        sys.exit("books.json has no books in it, so there is nothing to report.")
    print(format_report(books))


if __name__ == "__main__":
    main()
