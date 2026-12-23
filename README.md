# Sahi Kiraya

Fair fares and scam alerts for travellers in India, city by city, in Hindi and English.

Live site: https://ironman8318.github.io/sahi-kiraya/

## Editing

- `src/vrindavan.html` and `src/home.html` hold the page text, with both languages written as `[[Hindi||English]]`.
- Run `python3 src/build.py` after any change. It rebuilds the pages, sitemap and 404 page. Do not edit the built `index.html` files by hand.
- To move to your own domain, change `BASE` in `src/build.py` and rebuild. The address printed on the card images also needs changing.

## Rules for content

- Name areas and methods, never a hotel, shop or driver.
- Every price needs a source and a date. Say so when it is not official.
- Write in our own words. Do not copy posts from Reddit or Tripadvisor.
