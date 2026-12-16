# Book tracker

Scrapes books.toscrape.com with the Firecrawl MCP server and reports on prices.

## Common commands
- Run the report: `uv run python report.py`
- Run the tests: `uv run pytest`

## Files
- `books.json`: the collected data, 57 books from Travel, Mystery and Science.
- `report.py`: reads `books.json` and prints the report. It never calls Firecrawl or an LLM.
- `tests/test_report.py`: tests for the calculations, using made-up books.

## Data format
`books.json` is a list of objects with exactly these keys:
- `title`: text, in full, never cut short with `...`
- `category`: "Travel", "Mystery" or "Science"
- `price`: number in pounds
- `rating`: whole number from 1 to 5
- `in_stock`: true or false

## Rules
- Only scrape books.toscrape.com.
- Map before you scrape. Never crawl the whole site; ask me first.
- Use only the Firecrawl map and scrape tools. Ask me before making more than 3 calls in one task.
- Prices are numbers in pounds, never strings.
- Never print, log or save the Firecrawl API key.

## Scraping notes
- Mystery has two pages (20 + 12 books). Travel and Science have one each.
- Link text cuts long titles short. Take the title from the link's `title` attribute.
- Ask for HTML, not Markdown: the rating is only in a CSS class, such as `star-rating Four`.
