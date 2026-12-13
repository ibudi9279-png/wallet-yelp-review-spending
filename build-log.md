# Build log

Competition: u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd
Gate: one English line, 1-199 characters, in entry.txt; a wallet's Yelp
review of its owner's spending, star rating first, at least one specific
impulse buy or forgotten subscription.

Lessons applied: literal Yelp format (stars first, aggrieved-customer
voice); three beats (betrayal purchase -> layered wallet-only evidence ->
short closing sting); full character budget; discard the first-idea field.

Candidates drafted (briefly):
1. 2 a.m. snacks + forgotten subscriptions, "would not be carried again" — stock, discarded.
2. Marcus's $612 rent, $47.86 crypto candle, cashier whispers "You okay?" — strong witness beat.
3. $39.99 slimmer replacement "for travel", 14 loyalty cards, ex's photo, 37¢ — chosen base.
4. Replacement bought with the card inside the wallet — sharpening of 3.
5. $74.50 Maya birthday dinner, borrowed bus fare, expired coupons.
6. Emergency $20 spent on roses for a date who blocked him.
7. $16.99 language app unopened since March, dead gift cards.
8. $58.23 solo sushi at 1:08 a.m., delivery guy wishes wallet luck.
9. Survived wedding/moves/flooded pocket, $9.99 manifesting coin.
10. $129 budgeting course in four installments, celebrated with wings.
11. Payday partner -> Sunday evidence locker, pawn ticket, $2.17.

Kit: downloaded tarball (curl --http1.1 after urllib IncompleteRead cuts),
unpacked to kit/walletyelp-kit-20261214, all 8 per-file sha256 verified
against kit.json, cli/makefun.mjs hash matches.

Tests and revision recorded below after running.

First test: two runs to separate dirs byte-identical, 176 chars, no
trailing newline; guard rejected 200-char, blank, two-line, and no-star
inputs with exit 1. Revision: 176 left budget unused, so the line was
sharpened to candidate 4 ("using my own card, he bought my ... slimmer
replacement"), 194 chars. Re-test: two runs byte-identical, 194 chars,
205 UTF-8 bytes, no trailing newline, gate passes.
