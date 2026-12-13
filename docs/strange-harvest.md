# The streaming link that only the search engine saw

I was a producer and first AD on [Strange Harvest](https://strangeharvestmovie.com/). I built the film’s website too. When someone asks “Where can I watch it?”, answering in Spanish is easy. Working out which country they’re asking from is a different question.

Take a Canadian reader looking at the [Spanish page](https://strangeharvestmovie.com/es). The Watch section hid Hulu. The page still advertised Hulu in the Movie data a search engine could read. Changing the language to English kept the same contradiction.

## What the tool caught

I checked the HTML of both pages with the validator from [Shadewater SEO v0.1.0](https://github.com/BrinShadewater/Shadewater-SEO-Skill/releases/tag/v0.1.0). From the kit folder, you can check a saved page the same way.

```sh
python scripts/validate_schema.py film.html
```

The helper reported `Block 1: Missing @type`. That warning was about the outer `@graph` container. The Movie inside had a type. The useful clue was a level deeper. I compared each offer URL with the links under Watch in the very same HTML response. One offer had no matching card.

## One offer list, two readers

The [previous Spanish layout](https://github.com/BrinShadewater/Strange-Harvest-Web/blob/1f64e92654583f62190edaf5f5fdeaca9945a963/src/app/%28es%29/layout.tsx#L96-L119) kept a separate list of offers. [The fix](https://github.com/BrinShadewater/Strange-Harvest-Web/pull/92) takes the cards and structured offers from one catalogue. A link can be useful to a visitor without promising a rental in their country. If we don’t know the country, we keep international links and make no specific offer.

Here’s what the Canadian check returned for each language.

| Server-rendered page | Watch links | Structured offers | Offers missing from Watch |
| --- | ---: | ---: | ---: |
| Before | 5 | 3 | 1 |
| After | 4 | 1 | 0 |

The US Apple TV link also came off the Canadian page. The remaining structured offer names Canada. The same generic validator warning still appears. Counting warnings alone would have scored this as no improvement.

## Repeat the check

From a clean checkout of the [tested film revision](https://github.com/BrinShadewater/Strange-Harvest-Web/tree/98c51a3d2551ccac24ec058bb9df5a681c5e64b7), use the Node version in the project and run the following commands.

```sh
npm ci
npm run build
node scripts/check-watch-markets.mjs
```

[The test](https://github.com/BrinShadewater/Strange-Harvest-Web/blob/98c51a3d2551ccac24ec058bb9df5a681c5e64b7/scripts/check-watch-markets.mjs) checks English and Spanish for the US, Canada, Spain and an unknown location. All eight combinations failed against the previous implementation and passed after the change. These are checks of what the site advertises. We didn’t buy a rental or measure search rankings.

For your own site, start with the smallest promise a visitor can check. If the page advertises an offer, can the same visitor actually find the link?
