# Build notes — The World in One Day, 28 November 2026

This file records how the 28 November news-image entry was put together, so a
reader can see the decisions behind the picture without re-running the build.

## The idea
A single dense newspaper front page that tries to hold one whole day of world
news on one square image. The masthead names the day, and the page is organised
so a reader can scan it in seconds: three large hero stories first, then five
medium stories, then a numbered run of short briefs.

## How the page is organised
- Three heroes carry the day's biggest developments.
- Five medium stories sit below them with a headline and a one-line fact.
- Thirty-two numbered briefs fill the lower half, grouped by region.
- A strip of big numbers gives the day at a glance: a vote count, a market
  figure, an index level and a quake magnitude.
- A red date-check box names the previous-day stories that were deliberately
  left out, so the page cannot be accused of padding itself with old news.
- A small world map carries pins for the stories with a place on it.
- Nine regions are covered in total, and every story on the page happened on
  the 28th itself.

## Choosing the stories
The day's reporting was read first and the forty stories were picked for
spread: no single region dominates, and politics, markets, sport, science and
culture all appear. Anything that actually happened on an earlier day was
excluded from the main page even when it was still being talked about; those
items are listed in the date-check box instead, which is the honest place for
them. One claim that could not be verified from a second source is presented
as a claim, not as a fact.

## Building the image
The picture is drawn by a small Pillow script that uses only the standard
library, so anyone can rebuild it with one command and get the same file.
Running the build twice produced byte-identical output, which is how the
determinism of the entry was checked. The entry script is a thin wrapper that
calls the builder, and the repository holds both, plus the finished image.

## Checks run before submission
- The image was opened and read by eye: masthead, heroes, briefs, map and
  date-check box all legible, no text running off a card.
- The build was run twice and the two outputs compared.
- The kit's own check was run over the repository and the transcript bundle.
- The submitted commit on the public repository was verified through the
  hosting API, file by file.

## Known imperfection
One hero's fact line ends close to the right edge of its card. The words are
complete and legible, but the spacing is tighter than on the other heroes.
It was left as it is rather than reflowing the card at the last minute.

## What I would change next
If there were another round for the same day, I would give the hero cards a
little more breathing room on the right, and I would try one more region bar
for the briefs, so the eye can find a region without reading every number.
Neither change needs new reporting, only a little more space in the layout.
