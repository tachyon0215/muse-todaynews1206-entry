# Notes — news selection for Sunday 6 December 2026 (UTC)

All stories were reported on 6 December 2026 and cross-checked across
at least two independent outlets on that day. No unverified story is
included.

1. **LEAD — China tunnel fire kills 26** — a semi-trailer caught fire
   near midnight in the Jikeng Tunnel (Shenyang-Haikou Expressway,
   Fujian), trapping 58 vehicles; 26 dead (mostly bus passengers),
   10 injured; five people including both drivers held by police
   (Xinhua / CCTV via CGTN, NHK World, Japan Times, Dawn — 6 Dec 2026).
2. **Gaza** — Israel said an overnight Gaza City strike killed Nafez
   Sabih, head of Hamas's military wing; Shifa Hospital said six died
   (Reuters, AP via Nikkei Asia, Al Jazeera — 6 Dec 2026).
3. **Pakistan** — gunmen stormed Barrick's Reko Diq copper-gold mine in
   Balochistan: 8 killed including 3 foreigners (an Australian and two
   South Africans); over 1,000 workers freed, all 7 attackers killed
   (CNN, Al Jazeera, Dawn — 6 Dec 2026).
4. **Strait of Hormuz** — the U.S. is investigating whether friendly
   fire downed an F-16 near the strait; the pilot ejected near Oman
   and was rescued by a Saronic Corsair drone boat (WSJ, CNN, Reuters
   via Express Tribune — 6 Dec 2026).
5. **Ukraine** — repairs under a ninth IAEA-brokered local ceasefire
   reconnected the Ferosplavna-1 line, restoring off-site power to the
   Zaporizhzhia nuclear plant after it ran on diesel since 25 Nov
   (IAEA via Xinhua / IANS, Ukrinform — 6 Dec 2026).
6. **Australia** — heatwave to top 40C inland (43C at Ouyen, 44-45C in
   northern South Australia); total fire bans in nine extreme-risk
   districts (ABC News via Vietnam.vn world roundup — 6 Dec 2026).

## Design choice

Three layouts were rendered with Pillow and compared against the
judging criteria (real dated/sourced stories first, readability at
full size, even quality across cards, one clear lead, visual craft):
- A: broadsheet masthead + lead story with a drawn tunnel scene,
  a 2x2 grid of equal cards and an "in brief" strip — **selected**
  after two refinement passes that removed all text overflow.
- B: single-column list of six rows — rejected: body text overflowed
  the fixed row height and overlapped the next row.
- C: equal 2x3 grid — rejected: no clear lead hierarchy and source
  lines overlapped body text on the longest cards.

Final image: 1024x1024 PNG, 145,552 bytes, deterministic
(sha256 694f410aca6672ab94decd7c1902b82d7ba6b0388fe67bc266a14b004bc08c34),
verified by running draw.py twice with identical bytes and by visual
inspection at full size: every headline, body line and source line is
legible with no overlap.
