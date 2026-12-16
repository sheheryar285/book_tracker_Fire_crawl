import pytest

import report


def make_book(title, category, price, rating):
    return {
        "title": title,
        "category": category,
        "price": price,
        "rating": rating,
        "in_stock": True,
    }


BOOKS = [
    make_book("Sea Roads", "Travel", 10.00, 5),
    make_book("Hill Paths", "Travel", 20.00, 3),
    make_book("The Locked Shed", "Mystery", 6.00, 5),
]


def test_average_price():
    assert report.average_price(BOOKS) == pytest.approx(12.00)


def test_cheapest_book():
    assert report.cheapest_book(BOOKS)["title"] == "The Locked Shed"


def test_count_five_star():
    assert report.count_five_star(BOOKS) == 2


def test_count_five_star_when_there_are_none():
    books = [make_book("Plain Tales", "Travel", 8.00, 4)]
    assert report.count_five_star(books) == 0


def test_group_by_category():
    groups = report.group_by_category(BOOKS)
    assert len(groups["Travel"]) == 2
    assert len(groups["Mystery"]) == 1
    assert report.average_price(groups["Travel"]) == pytest.approx(15.00)


def test_missing_file_gives_a_clear_message(monkeypatch, tmp_path):
    monkeypatch.setattr(report, "BOOKS_FILE", tmp_path / "books.json")
    with pytest.raises(SystemExit) as error:
        report.main()
    assert "books.json was not found" in str(error.value)
