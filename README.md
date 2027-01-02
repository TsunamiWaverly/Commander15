# Pre-M15 Commander (installable web app)

Searches every Magic card with a printing before Magic 2015 (Scryfall query `date<m15 game:paper`).
On first launch it downloads the card list from Scryfall and stores it on the device; after that
searching works offline (card images still need a connection).

## Put it on your iPhone
The app must be served over HTTPS. Easiest free route from the phone itself (GitHub Pages):
1. Unzip this folder in the Files app.
2. In Safari, sign in at github.com and create a new public repository.
3. Choose "uploading an existing file", select all files from the unzipped folder, and commit.
4. Settings > Pages > Deploy from a branch > main, folder / (root). Wait a minute for the URL.
5. Open that URL in Safari > Share > Add to Home Screen.
6. Open it from the Home Screen and tap "Download cards".

Any other static host works too (Netlify, Cloudflare Pages). Opening index.html straight from
Files will not work, because phones block storage and service workers on file:// pages.

## Using it
- Search words are ANDed. Use "quotes" for a phrase and a leading minus to exclude (add -black).
- Tap "Set commander", pick a legendary creature, and every result is limited to cards that fit its color identity (the commander itself is hidden). Change or remove it any time.
- Without a commander, the color buttons are your commander's colors: "Fits within" shows every card you can legally
  run in that identity; "Exactly" shows only that identity.
- Filters: card type, max mana value, sort (name, mana value, EDHREC popularity, oldest).
- Cards Scryfall lists as banned or not legal in Commander are flagged; a checkbox hides them.
- Updates > Update cards refreshes the list. Scryfall allows only 2 searches a second, so the download takes a minute or two. If Scryfall blocks it, the app waits and retries, and if it still stops you can tap Resume to continue from where it left off.

Card data and images: Scryfall. Unofficial; not affiliated with Wizards of the Coast.

## Deck builder
- Tap **+** on any search result to add it to your deck. Tap again to remove it. Basic lands and
  "any number of cards" cards (like Relentless Rats) stack instead.
- The **Deck** button (top right) shows the card count. Inside you can keep several decks, rename them,
  set the commander, and see a mana curve, cards grouped by type, and warnings for off-color,
  banned, duplicate or missing cards. The count includes the commander and targets 100.
- Import: paste a list (one card per line, like `1 Sol Ring`). Cards not printed before M15 are listed as
  "Not in this format". Sideboard sections are skipped, and a `Commander` section sets the commander.
- Export: Copy deck list (or Share on iPhone).
- Decks are saved on the device.

## Choosing a commander
- **Set commander** opens a picker of every legendary creature (and any card that "can be your commander").
  Search matches name, type line and rules text, with "quotes" and -exclusions, like the main search.
- **Refine** narrows the list by color identity (exactly these colors, or these or fewer), max mana value,
  and themes such as Tokens, Graveyard, +1/+1 counters or Sacrifice. Themes are guessed from the commander's
  rules text, so treat them as a starting point. You can sort by EDHREC popularity.
- **Ideas** (on every commander in the picker, and on the commander bar once one is set) shows EDHREC's
  suggestions for that commander, limited to cards printed before M15, with the synergy score and the share of
  decks that play each card. EDHREC's own theme tags (Reanimator, Mill and so on) switch the list. From the
  picker it is a preview, with a **Use as commander** button. Once a commander is set, each suggestion has a
  + button that adds it to your deck.
- EDHREC has no official API. The app reads the same JSON pages the EDHREC site uses, one page when you open
  Ideas, and keeps it for a week. If EDHREC blocks the request or has no page for a commander, the sheet says so
  and links to the commander's page on edhrec.com.

## Seeing a card full size
Tap any card image or name to open it full screen with the large picture and its full rules text. This works on
the commander at the top (the picture is larger now and shows the first lines of its rules text), on result
thumbnails and the picture inside an expanded result, on commanders in the picker, on EDHREC suggestions, and on
the names in your deck list. Close it with the Close button (or Escape on a keyboard).

## Silver border and not-legal filters
Downloads include silver-border and Un-set cards printed before M15 (Scryfall hides these from ordinary searches, so the app runs a second search, `date<m15 border:silver`, for them). In Filters, "Show only cards that are not legal" has one chip per reason (Silver border, Un-set / funny, Conspiracy, Ante, Banned, Other not legal). A card counts as Silver border if any of its printings is silver, even when its oldest printing is not.

## Game Changers
Cards on Wizards' Commander Game Changers list carry a gold **Game Changer** label in search, the commander picker, Ideas, deck rows, the maybe board and the full-size view. The deck sheet shows how many your deck contains (commander and conspiracy included). The list comes from Scryfall's `is:gamechanger` search, is fetched once in the background and refreshed whenever you tap Update cards.

## Continuous lists

Search results, the commander picker and EDHREC ideas all load as you scroll; there is no Show more button.

## Tribal theme

A commander counts as Tribal only if its text names a creature type (for example "Goblins you control", "each Elf") or says "creature type" or "chosen type". Generic anthems such as Elesh Norn's "Other creatures you control get +2/+2" no longer count.

## EDHREC themes

Picking a theme in Ideas loads that theme's EDHREC page and keeps only cards played more often in those decks than in the commander's decks overall (shown as "+N% vs all decks"). The message shows how many decks the theme has, and warns when there are fewer than 10.

## Cassie mode

In Filters, tick "Cassie mode" to show only cards that have a 2015-frame printing on or after M15, each shown with its newest 2015-frame printing (image, set, year, and the Scryfall link). The first time, it asks you to download those printings (one extra search, a few minutes, kept on the device). The mode is remembered, applies to search, the commander picker and EDHREC ideas, and untick it to go back to the original printings.

## EDHREC categories in Ideas

Each commander's Ideas sheet has an "EDHREC categories" row built from the lists EDHREC itself publishes for that commander (for example New Cards, Top Cards, High Lift, Creatures, Instants, Sorceries, Utility Artifacts, Enchantments, Planeswalkers, Utility Lands, Mana Artifacts, Lands). Each chip shows how many pre-M15 cards it holds. Categories combine with the theme chips and Cassie mode. Only lists EDHREC actually has for that commander appear.

## Not-legal cards are hidden by default

Cards that are not legal in Commander (banned, silver border, conspiracies and so on) no longer appear in search, the commander picker or Ideas until you tick "Show cards that are not legal in Commander" in Filters. The three unbanned cards (always labelled Game Changers here) still count as legal. Picking a category chip (for example Silver border) shows that category even while the box is unticked. Search and Ideas tell you how many were hidden.

## Retro frame filter

In Filters, tick "Retro frame" to show only cards that have a retro-frame printing. Each card appears once, shown with its foil retro printing if it has one (otherwise its newest). Cards with a foil version come first. Tap a card to see every retro-frame printing nested under it (set, year, foil or nonfoil); tap one to view it full size. It needs a one-time download of those printings (a few minutes, kept on the device) and also limits the commander picker and Ideas to cards with a retro-frame printing.

The download searches Scryfall for `frame:retro`. If Scryfall does not accept that keyword, the app automatically tries `is:retro` and then `(frame:1993 or frame:1997)`.

## Owned checklist and buying the rest

In the deck sheet every card (and the commander) has an "Own" button. Tap it to mark a card as one you already have; for a card you run several copies of it counts up ("Own 2/4") and wraps back to zero. The sheet shows how many cards you have and how many are left to buy, plus "Mark all owned" and "Clear owned". What you own is saved with each deck on this device.

"Buy the rest…" lists only the cards you do not own (any printing) and offers:
- TCGplayer: opens Mass Entry with the list filled in (and copies it). Review the matches there and tap Add to Cart.
- Mana Pool: copies the list and opens their import page (manapool.com/add-deck); paste it there and add the matches to your cart.
- Copy list: copies the lines to paste anywhere.

Neither store lets a web page fill a cart for you, so the last tap (Add to Cart) is yours.

## Choosing a printing

Under each card name in the deck sheet is a "Any printing ▾" button (commander included). Tap it to load that card's printings from Scryfall (set, number, year, picture) and pick one, with Nonfoil or Foil where it exists. "Any printing" clears the choice. The choice is saved with the deck.

"Buy the rest…" carries the picks across: TCGplayer gets lines like `1 Sol Ring [C21] 263`, and the copied/Mana Pool list uses `1 Sol Ring (C21) 263 *F*` (the `*F*` marks foil). A "Use the printings I picked" tick box lets you fall back to plain card names if a store does not recognise a set code. TCGplayer Mass Entry has no foil field, so choose foil on its listings after the list opens.

A printing you pick for a deck card is also the one shown everywhere that card appears (lists, the full-size viewer, its Scryfall link), with a note saying it is the printing picked for your deck.

TCGplayer note: Scryfall collector numbers with symbols (for example `325★`) are not valid on TCGplayer, so for those only the set is sent (`[7ED]`). If TCGplayer shows "unable to automatically add the items to your cart" after the link opens, use "TCGplayer (paste)": it copies the list and opens plain Mass Entry so you can paste it, fix any flagged lines, and add to cart yourself.

## Maybe board
Cards you're considering but haven't committed to. Tap the ☆ beside the + on any search result or Ideas row to put a card on the maybe board (★ means it's there; tap again to remove). In the deck sheet the maybe board is listed under the deck with **To deck** and ✕ buttons, and every deck row has a **Maybe** button to bench a card. Maybe cards never count toward the 100, the issues list, the mana curve, the owned checklist or the buy lists. Adding a card to the deck takes it off the maybe board. Export adds a `Maybeboard` section, and importing a list with a `Maybeboard` header fills the board. Each deck has its own maybe board.

## Conspiracy slot
Every deck has a second command-zone slot for a Conspiracy, set up like a "partner" commander. Under the commander on the main screen, tap **Set conspiracy** to open a searchable list of every Conspiracy card in your downloaded data (they are not Commander-legal, so they are listed regardless of the hide-illegal setting). The chosen card gets the same display as the commander: thumbnail, name and rules text; tap the thumbnail or text for the full-size view (it uses the printing you chose), **Change** to swap, ✕ to clear. In the deck sheet the commander and conspiracy sit together at the top (not repeated in the card list below), each with its printing choice, Own button and Change button. The conspiracy sits beside your commander, so it is **not** one of the 100 cards and has no color-identity restriction. Both are included in the owned checklist and buy list, and in exports. Each deck keeps its own pick. Export adds a `Conspiracy` section, and importing a list with a `Conspiracy` header sets the slot.

## Update prompts
- **New app version:** the app checks for a new release on launch and whenever you come back to it. When one has been installed, a banner at the top says "A new version of the app is ready" with a **Reload** button. (When you publish a new version, bump `VERSION` in `sw.js` and `APP_VER` in `index.html`.)
- **New card data:** at launch (at most every 6 hours) the app asks Scryfall for the timestamp of its daily card data. If Scryfall's data is at least a week newer than your saved list, a banner offers **Update cards**; ✕ snoozes it for 3 days. Scryfall does not publish a changelog, so the timestamp is the signal: it means *something* may have changed (legalities, errata, new printings), not that it definitely has. A version of the app that needs fields your saved list lacks also prompts for a fresh download (`DATA_VER` in `index.html`).
- **Check for updates:** in Updates there is a **Check for updates** button that checks the app and the data right away and says whether you are current, even for small gaps.
- **What changed:** after each update the Updates panel lists the cards whose legality changed, whose rules text or name changed (errata), and any added or removed, so you can see what the update actually did. The first download has nothing to compare with.
- The Game Changer list is also refreshed in the background about once a week.

## Feedback form
The **Feedback** button next to Updates opens a form for feature ideas, design feedback and bug reports (type, message, optional email for a reply). It sends the type, message, optional email, app version and browser string; no deck or card data. A hidden spam trap and a 30-second limit between sends keep bots out.

The app is a static site, so submissions go to a form service that emails them to you. To switch it on:
1. Create a free form at [formspree.io](https://formspree.io) (or [web3forms.com](https://web3forms.com)) that sends to your email.
2. Copy its endpoint URL (Formspree looks like `https://formspree.io/f/abcdwxyz`).
3. In `index.html`, paste it into `const FEEDBACK_URL = '';` near the top of the script. For Web3Forms also paste its access key into `FEEDBACK_KEY`.
4. Commit, then bump `VERSION` in `sw.js` and `APP_VER` in `index.html` as usual.

Until `FEEDBACK_URL` is set, the Send feedback button stays hidden.

## Export to Moxfield
The deck sheet has an **Export to Moxfield** button. It copies your list in Moxfield's text format with the printing you picked for each card (`1 Sol Ring (LEA) 270`, foils marked `*F*`; cards with no printing picked are plain names), then opens Moxfield's import page where you paste it. Commander and conspiracy go under a `Commander` heading, the rest under `Deck`, and the maybe board under `Maybeboard`.

Moxfield does not offer a public way for a website to create decks in someone's account, so the last step (pasting) is theirs. Check the first import to see that Moxfield reads the headings the way you expect.

**Sending a copy to the app's creator:** below the button is a checkbox, "Also send a copy of this decklist (with its name) to the app's creator". It is always visible, **unticked by default**, and remembers the person's choice. When ticked, the list, deck name, commander, conspiracy and card count go to the same Formspree form as the feedback form (so they count toward Formspree's monthly limit); nothing is sent when it is unticked. To start it ticked, set `SHARE_DEFAULT = true` near the top of the script. The checkbox text must stay accurate if you change what is sent.

## Share deck link
**Share deck link** (deck sheet, next to Export to Moxfield) makes a link that contains the whole deck: name, commander, conspiracy, quantities, maybe board and the printing picked for each card. On a phone it opens the share sheet; elsewhere it copies the link. Opening the link offers to add the deck as a **new** deck (it never overwrites one), and the printings are looked up from Scryfall in the background.

The deck lives in the part of the link after the `#`, which browsers never send to any server, so sharing a link involves no account, no form service and nothing is sent to you. Links are about 1.5–3 KB. If someone opens a link before downloading the card list they are asked to download it first. Cards that are not in this format are skipped and counted. Note that a link tapped on an iPhone opens in Safari, which keeps its own saved decks and card list separately from the version installed on the Home Screen.

## Visual spoiler (mtg.wtf)
**Visual spoiler (mtg.wtf)** copies your list as one plain list (commander and conspiracy first, then the deck, each line with the printing you picked, like `1 Sol Ring (LEA) 270`) and opens [mtg.wtf/deck/visualize](https://mtg.wtf/deck/visualize), a free deck visualizer. Paste the list into its box, tap Submit, then save or share the picture it makes. The page has no documented link or API for pre-filling a deck, so the paste step is the person's. The maybe board is left out. Check the first result: if mtg.wtf does not read the `(SET) number` part or the commander line the way you want, say so and the list format can be changed.

## Ban list rules and Commander Brackets (v42)
- **Ban-list rule**: a card that is banned in Commander and moves to Game Changer is unbanned here too (Griselbrand and Sylvan Primordial, Dec 14 2026). Your own overrides (Prophet of Kruphix, Mana Crypt, Iona) are always kept.
- **This format never adds bans**: on first run the app records which cards are banned, and any later Commander ban is ignored (listed in the Updates panel). To pin a card as legal on a fresh install, add its lowercase name to `KEEP_LEGAL`.
- **Game Changer list patch**: the Dec 14 2026 additions (Entomb, Demonic Consultation, Tainted Pact, Displacer Kitten, Mana Drain, Mox Opal, Mox Amber, Gemstone Caverns, Griselbrand, Sylvan Primordial) and removals (Biorhythm, Coalition Victory, Consecrated Sphinx, Panoptic Mirror) are applied until 28 Dec 2026, after which Scryfall's list is used as is.
- **Bracket estimate** (deck sheet, above Export): counts Game Changers, permanent fast mana, extra turns, mass land denial and known two-card combos, and shows the lowest bracket the list fits (beta brackets 1–5). Combos and land denial are only partly detectable, so there is a tick box for combos you know about. The maybe board is not counted.

## v43
- Rofellos, Llanowar Emissary is added to your own overrides (with Prophet of Kruphix, Mana Crypt and Iona): always legal here and always labelled Game Changer.

## v44
- **Reserved List tag**: cards on the Reserved List (Scryfall's `is:reserved`) get a red "Reserved List" label next to the name in search results, the commander picker, suggestions, the deck and the maybe board. The list is fetched with the Game Changers (first run and weekly) and cached on the device, so no card re-download is needed.

## v45
- Footer now carries the Wizards Fan Content Policy disclaimer and a Scryfall credit.
- The home-screen icon was unaltered card art; it is replaced with an original design (no Wizards art, logos or mana symbols).

## v46
- Sundering Titan and Primeval Titan added to your overrides: always legal here and labelled Game Changer.

## v47: prices and budget
- **Prices** come from Scryfall (TCGplayer market estimates, USD, updated daily) and are cached on the device for about a day. They are fetched for the cards in the active deck when the deck sheet is open, and show next to each card in the deck list. Search results do not show prices.
- **Cheapest price** of a card = Scryfall's lowest-priced paper printing (`prefer=usd`), regardless of the printing you pick.
- **Budget** (deck sheet): the total of the cheapest prices for every card in the deck (commander and conspiracy included, maybe board excluded), regardless of what you own. A bar shows how close you are, and a toast warns when an addition takes the deck over.
- **Buy the rest**: costs only the cards not marked owned, using the printing (and foil/nonfoil) you picked, otherwise the cheapest. The summary and the Buy panel show the total and how much more it is than the cheapest printings. The printing picker shows each printing's price.

## v48
- Cards on the Commander Brackets permanent fast mana list (Moxen like Mox Opal, Mana Vault, Gaea's Cradle, Ancient Tomb and so on) get a green "Fast mana" label next to the Game Changer label.

## v49
- **Copy / Share in the deck sheet** now keeps each card's picked printing (`1 Sol Ring (LEA) 270`, `*F*` for foil), like the Moxfield and mtg.wtf exports already did. Importing such text still works; the printing part is ignored on import.
- **Share deck link** now makes a short link through is.gd (TinyURL as a backup). The shortener sees the whole link, which contains the deck, and the message says which service was used. If neither answers within a few seconds the long link is offered instead. Copy and Share buttons appear under the link, because the wait uses up the tap that browsers need for copying.

## v50
- A card added to a deck, the maybe board, or set as commander or conspiracy keeps the printing that was on screen at that moment (default earliest printing, the Cassie-mode or retro-frame printing, or the foil shown). It is used by every export and by "Buy the rest", and you can still change it with the printing picker or clear it with "Any printing". Cards already in a deck are not changed.

## v51: shared links and the Home Screen app
- iPhones always open links in Safari, never in a Home Screen web app, and Safari has its own separate storage (that is why it asked for the card list). There is no setting or code that changes this on iOS.
- Workaround: a shared link opened in Safari now shows **Copy link**. In the Home Screen app, paste the link into the deck sheet's Import box and tap **Import into deck**; it opens as its own deck, printings included, with no card download in Safari.

## v52
- Yawgmoth's Bargain added to your overrides: always legal here and labelled Game Changer.

## v53: why a card is banned
- Open any card's large view: if it is banned in Commander, a box explains why, whether it is legal in this format and why (your overrides, the Game Changer rule, or the no-new-bans rule), and links to the mtgcommander.net Banned List and, where there is one, Wizards' announcement.
- The summaries are written in the app's own words from the Banned List page and the September 2024, February 2026 and December 2026 announcements, so they can go stale. Banned cards with no stored summary say so; ante and conspiracy cards get the category rule.

## v54
- Cards this format allows despite a Commander ban (your overrides) get a collapsible "Why this format allows it" section in the Why it is banned box: points for that card, the general case, and the strongest objection. The text is in `LEGAL_WHY` and `LEGAL_SHARED` in index.html if you want to edit it. Sundering Titan, Primeval Titan and Yawgmoth's Bargain only show the general case so far.

## v55
- The Dec 14 2026 explanations for Griselbrand, Sylvan Primordial, Iona and Sundering Titan now follow Wizards' own article instead of secondhand recaps.

## v56
- Trimmed the Griselbrand and Sylvan Primordial explanations to the points that two separate readings of Wizards' Dec 14 article agree on.

## v57
- Primeval Titan, Sundering Titan and Yawgmoth's Bargain now have their own "Why this format allows it" points (official reasons they could be unbanned plus your reasoning), and the general list gained two lines: accessibility alone is not a reason to ban, and a short ban list lets rarely played cards be played.

## v58
- Yawgmoth's Bargain's "why this format allows it" now notes that it is on the Reserved List.

## v59
- Each allowed card's "Why this format allows it" now lists only the points that apply to that card. The shared general list is gone. Rofellos is recorded as being on the Reserved List.

## v60
- For a card this format allows despite a Commander ban, the card view now leads with "Why this format allows it" (open, not collapsed), then "Why Commander bans it". The app refers to the owner as "this format's creator" instead of "you".

## v61: Rules judge and Comprehensive Rules updates

- New **Rules** button in the header opens the Rules judge: **Ask the judge** and **Search rules** (rule numbers, keywords, glossary). Tap any rule number to read the full wording.
- **No AI and no account needed.** Ask the judge finds the cards from your card list, the glossary terms, and the rules your question touches, and lays them out with tappable rule numbers. It is a lookup, not a ruling. Under "AI connection (optional)" someone can add their own Anthropic API key to get written rulings; the key stays in that browser and goes only to api.anthropic.com.
- The rules are kept on the device (IndexedDB), so they work offline.
- **Keeping the rules current.** `.github/workflows/update-cr.yml` runs daily on GitHub. `tools/update_cr.py` reads magic.wizards.com/en/rules, downloads the TXT, and (only if it changed) commits `cr/cr.txt` and `cr/cr.json`. The app compares `cr/cr.json` with the rules saved on the device, at most every 6 hours, and shows an "Update rules" prompt. Updates panel → Check for updates also checks. The first time it needs to run once: GitHub → Actions → Update Comprehensive Rules → Run workflow. If finding the link ever fails, run it with the TXT URL filled in.
- The service worker does not cache `cr/`.
- Upload the whole folder, including the hidden `.github` folder, to the repository.

## v62: Human judges instead of AI

- The optional Anthropic API key is gone. Nothing in the app uses AI.
- Rules judge → **Ask a human judge** opens the Magic Judges rules chat (chat.magicjudges.org/mtgrules) in a new tab and copies the question, the format and the Oracle text of any cards it recognises, so they can be pasted in. That chat is run by Magic Judges volunteers and is not affiliated with Wizards of the Coast.
- **Look up rules** still works offline: it lists the cards, glossary terms and rules a question touches.

## v63: Official card rulings and prepared rulings

- **Official rulings in the card viewer.** Open a card and expand "Official rulings". They come from Scryfall's rulings (Wizards of the Coast rulings, plus notes marked as Scryfall's), are fetched only when expanded, and are kept on the device for 30 days, so a card works offline after the first look.
- **Rules judge:** when a question names a card from the card list, its official rulings are included in the answer.
- **Prepared rulings.** About 40 common situations (trample and deathtouch, first and double strike, lifelink, the stack, playing lands, layers, commander tax and damage, and more) have a written ruling that appears first in the answer. Each cites Comprehensive Rules numbers that were checked against the rules effective November 6, 2026. The cited number is tappable and shows the current rule text. If a rules update renumbers a rule, the number shows in red as "(not found)".
- Prepared rulings are in the `PREP` list in `index.html`. Add or correct one there.

## v64: Rulings in the expanded result row

- The "Official rulings" drop-down now also appears in the expanded view of a search result (tap a card row), below "View on Scryfall". It loads only when opened, and shares the same 30-day saved copy as the card viewer.

## v65: Human judges inside the app (Libera.Chat)

- **Ask a human judge** now opens a sheet with Libera.Chat's own web client (Gamja) joined to **#magicjudges-rules**, the Magic Judges rules channel, using the embed method Libera documents at libera.chat/guides/webchat. Your question is copied first, on one line, so it can be pasted in as a single message.
- The sheet also has "Copy question again", "Open in its own tab" (the same Libera client) and a link to the Magic Judges page (chat.magicjudges.org/mtgrules).
- The frame loads once per session, so the connection stays alive while the sheet is closed.
- Chat messages are public and go straight to Libera.Chat; the app never sees them.
