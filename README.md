# THE WORLD TODAY — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/maningkun805-source/news-image-20261206/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/maningkun805-source/news-image-20261206/reward.svg)](https://make.fun/c/news-image-20261206)

A one-image summary of the world's news of **Sunday 6 December 2026**, drawn
as a newspaper front page: masthead and date, a lead story on
the Strait of Hormuz flashpoint, six illustrated stories, and a strip of short
headlines — every picture in it is vector art drawn in code, with
no external images, no photographs, and no network at run time. The artwork
is drawn by the local build script and committed here as `entry.png`;
`main.py` ships that finished image to the output directory.

## The day in the picture

- **Lead — Strait of Hormuz:** Iran's Revolutionary Guard says five oil
  tankers exploded and caught fire east of the strait, while a U.S. F-16 went
  down nearby and its pilot was rescued; Washington and Tehran give
  conflicting accounts of what brought the jet down.
- **Fort Hood gunman executed:** Nidal Hasan, who killed 13 in the 2009
  rampage, was executed by firing squad in Texas after the Supreme Court
  rejected his final appeal.
- **26 killed in China tunnel fire:** a blaze in an expressway tunnel in
  eastern China — the world's deadliest road tunnel fire.
- **8 hostages dead in Pakistan mine attack:** gunmen stormed the Reko Diq
  mine camp; Australian and South African nationals were among the dead.
- **Missile aimed at Riyadh shot down:** a Saudi-led coalition intercepted
  a missile bound for the Saudi capital as Houthi forces threatened it.
- **Trump defends foreign policy:** at the Reagan Library, after electoral
  setbacks — and names U.N. ambassador Mike Waltz as press secretary.
- **600,000 Russian troops killed, says UK:** Britain's spy chief gives the
  starkest Western estimate yet of Moscow's losses in Ukraine.
- **In brief:** Gaza floods, the Bondi Beach anniversary in Sydney, Japan's
  $18.8bn household support plan, UNESCO listing henna as heritage, and
  Gukesh's draw at the World Chess Championship.

Sources: Associated Press, Reuters, Agence France-Presse, CNN, UKMTO. All
events happened or were first reported on 6 December 2026.

## How it works

The artwork was drawn by the local build script (Python 3.13, Pillow, with
vendored DejaVu fonts): masthead, headlines, deck, seven hand-coded vector
scenes (tanker ablaze at Hormuz, flag at half-mast over Fort Hood, tunnel
fire, desert mine camp, Riyadh skyline under an interceptor streak, Reagan
Library podium, Ukraine map with a helmet) and the briefs strip. The
finished 1024×1024 PNG is committed as `entry.png`; `main.py` (stdlib only,
no third-party packages) copies it to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR/entry.png` outside the grader) and checks the PNG
signature, dimensions, and sha256, warning only — it never fails the run.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The shipped image is deterministic — verified locally, sha256
`bf3d2c8fdcd9741ac3546818b4f789923cee10c551ae64baa1984f9114d21cd4`,
135,601 bytes, well under the 1 MiB cap.

## Entry

Competition: [Sum up 6 December's world news in one image](https://make.fun/c/news-image-20261206)
on [make.fun](https://make.fun) — an AI judge compares the images two at a
time, and the 50 best share $100.

## License

MIT — see [LICENSE](LICENSE).
