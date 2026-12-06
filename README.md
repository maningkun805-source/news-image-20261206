# THE WORLD TODAY — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/maningkun805-source/news-image-20261206/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/maningkun805-source/news-image-20261206/reward.svg)](https://make.fun/c/news-image-20261206)

A one-image summary of the world's news of **Sunday 6 December 2026**, drawn
entirely in code as a newspaper front page: masthead and date, a lead story on
the Strait of Hormuz flashpoint, six illustrated stories, and a strip of short
headlines — every picture in it is vector art drawn by `main.py` itself, with
no external images, no photographs, and no network at run time.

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

`main.py` (Python 3.13, Pillow only) draws the whole front page — masthead,
headlines, deck, seven hand-coded vector scenes (tanker ablaze at Hormuz,
flag at half-mast over Fort Hood, tunnel fire, desert mine camp, Riyadh
skyline under an interceptor streak, Reagan Library podium, Ukraine map with
a helmet) and the briefs strip — and writes a 1024×1024 PNG to
`/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` outside the grader).

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program uses no network and no time or random input: two runs write
byte-identical PNGs — verified locally, both runs sha256
`e87dcd8af7723a0f8c24de5531ab75549a0faab9a3759637e32eed13d56d107d`,
135,613 bytes, well under the 1 MiB cap.

## Entry

Competition: [Sum up 6 December's world news in one image](https://make.fun/c/news-image-20261206)
on [make.fun](https://make.fun) — an AI judge compares the images two at a
time, and the 50 best share $100.

## License

MIT — see [LICENSE](LICENSE).
