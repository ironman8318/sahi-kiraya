# Sahi Kiraya

Fair fares and scam alerts for travellers in India, city by city, in Hindi and English.

Live site: https://ironman8318.github.io/sahi-kiraya/

## Editing

- Cities are in `src/cities_india.py` and `src/cities_world.py`. Text is written as `Hindi||English`. Vrindavan has its own page in `src/vrindavan.html`, and the home page is `src/home.html`.
- To add a city, copy an existing entry and change it. The home page, search, sitemap and links update by themselves. Also change the number of destinations in the home page title in `src/build.py`.
- Run `python3 src/build.py` after any change, then `python3 src/images.py path/to/node_modules city-name` to redraw that city's card. Do not edit the built `index.html` files by hand.
- Every push to `main` goes live by itself.
- To move to your own domain, change `BASE` in `src/build.py`, rebuild and redraw all cards.

## Rules for content

- Name areas and methods, never a hotel, shop or driver.
- Every price needs a source and a date. Say so when it is not official.
- Write in our own words. Do not copy posts from Reddit or Tripadvisor.
