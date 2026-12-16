# Book tracker

A price report for a bookshop owner who wants to compare their prices with a
competitor's. The competitor, [books.toscrape.com](https://books.toscrape.com),
has no API, so its Travel, Mystery and Science books were collected from its web
pages with [Firecrawl](https://firecrawl.dev) and saved in `books.json`.

The report reads only that file. It doesn't need an API key or Firecrawl.

## Run the report

You need [uv](https://docs.astral.sh/uv/).

```
uv run python report.py
```

It prints the number of books, the average price, the cheapest book, the number
of 5-star books, and the number of books and average price in each category.

## Run the tests

```
uv run pytest
```

## Collect the data again

You need Node.js, Claude Code and a Firecrawl API key.

1. Put the key in your shell, not in a file in this folder:
   `export FIRECRAWL_API_KEY="fc-your-key-here"`
2. Add the MCP server:
   `claude mcp add firecrawl -e FIRECRAWL_API_KEY="$FIRECRAWL_API_KEY" -- npx -y firecrawl-mcp`
3. Start `claude` in this folder and check with `/mcp` that firecrawl is connected.
4. Ask Claude: "Map https://books.toscrape.com and list the category pages. Then
   scrape every Travel, Mystery and Science book into books.json, in the format
   in CLAUDE.md." Mystery has two pages, so this takes four scrapes.
5. Run the report, and check the new data against the website.

## What was checked

**By script.** The four category pages were downloaded again without Firecrawl,
and all five fields of all 57 books were compared with `books.json`. There were
no differences. No titles are cut short or repeated within a category.

| Category | Books on the site | Books in books.json |
| -------- | ----------------- | ------------------- |
| Travel   | 11                | 11                  |
| Mystery  | 32 (20 + 12)      | 32                  |
| Science  | 14                | 14                  |

**Fixed.** The Travel books were collected first and had no `category`, so it was
added. No other values needed to change.

**By hand, in a browser.** I opened each category page and compared the number of
books with `books.json`: Travel 11, Mystery 32 and Science 14, all the same. I then
compared these nine books with the website, field by field. Everything matched, so
nothing needed fixing.

| Category | Title | Price | Rating | In stock | Matches? |
| -------- | ----- | ----- | ------ | -------- | -------- |
| Travel | It's Only the Himalayas | £45.17 | 2 | yes | yes |
| Travel | A Summer In Europe | £44.34 | 2 | yes | yes |
| Travel | 1,000 Places to See Before You Die | £26.08 | 5 | yes | yes |
| Mystery | Sharp Objects | £47.82 | 4 | yes | yes |
| Mystery | Delivering the Truth (Quaker Midwife Mystery #1) | £20.89 | 4 | yes | yes |
| Mystery | 1st to Die (Women's Murder Club #1) | £53.98 | 1 | yes | yes |
| Science | The Most Perfect Thing: Inside (and Outside) a Bird's Egg | £42.96 | 4 | yes | yes |
| Science | The Grand Design | £13.76 | 3 | yes | yes |
| Science | The Selfish Gene | £29.45 | 1 | yes | yes |
