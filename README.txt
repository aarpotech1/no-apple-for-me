NO APPLE FOR ME 

A cookie for the cookie generator, built on January 1, 2027.

WHAT IT DOES
The generator stamps the cookie (no_apple_for_me.py, stamp()). Any
the owner app or storefront that calls the door check (check()) reads
the visitor's cookies, and a visitor carrying the ban cookie is turned
away with the owner's message on the screen.

WHAT IT CANNOT DO
A cookie cannot ban anyone from Apple's store. Cookies live in the
browser that took them, on the site that set them; Apple never reads
anyone else's cookies. This ban is enforced in the owner's own house, by
the owner's own programs, under the owner's own rules.

WHY IT EXISTS
On January 1, 2027, Apple blocked a paying customer from downloading an
app he had just paid for -- "There is a billing problem with a previous
purchase" -- over a charge for goods that were never delivered, and
would not refund him unless he paid a second time.

THE SWITCH
ENABLED in no_apple_for_me.py is the on/off switch. Off means the door
check turns nobody away.

FILES
- no_apple_for_me.py ....... the generator stamp + the door check
- no-apple-for-me.cookie .......... a stamped sample cookie
- test_no_apple_for_me.py .. the tests (python3 test_no_apple_for_me.py)
- CREDITS.txt, FCC-NOTICE.txt, COOKIE-CONSENT.txt



TESTERS WANTED
This is given away free, and testers are asked for. Take it, stamp the
cookie, wire the door check into your own app or page, and report what
happened: did the carrier get turned away, did clean visitors pass,
did the switch work? Open an issue or a discussion on the GitHub repo
with your results. Every tester gets thanked by name in the credits,
per house law.
