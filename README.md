# The World in One Day — Saturday, 5 December 2026

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261205)
[![entry](https://img.shields.io/badge/entry-news--image-green)](https://make.fun/bounty/news-image-20261205)
[![license](https://img.shields.io/badge/license-MIT-yellow)](./LICENSE)

Entry for the make.fun bounty ["Sum up 5 December's world news in one image"](https://make.fun/bounty/news-image-20261205).

## The image

A newspaper front page, composed for the day's news as reported on
5 December 2026:

- **Lead — Fujian tunnel fire, China.** A truck fire in a highway tunnel
  in Fujian province; 26 dead, mostly from smoke inhalation.
- **U.S. F-16 down near the Strait of Hormuz.** The jet crashed off Oman;
  a U.S. drone boat recovered the pilot.
- **Hostages seized at the Reko Diq copper mine, Pakistan.** Separatists
  took about 30 hostages; five people killed.
- **Missile hits a Kyiv mall, Ukraine.** A Russian strike on a shopping
  centre kills at least four people.
- **Footer — markets:** S&P 500 −1.47%, Nasdaq −2.37%, Nikkei −2.70%,
  Brent $91.63.

The four scene illustrations were generated for this entry; the masthead,
headlines, captions and footer were drawn as crisp text so every word
stays legible. `compose.py` rebuilds `entry.png` from the scene files.

## The program

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png`. No network, no randomness: two runs write the same
bytes.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
