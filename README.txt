APPLE-BAN COOKIE 

A cookie for the cookie generator, built on January 1, 2027.

WHAT IT DOES
The generator stamps the cookie (apple_ban_cookie.py, stamp()). Any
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
ENABLED in apple_ban_cookie.py is the on/off switch. Off means the door
check turns nobody away.

FILES
- apple_ban_cookie.py ....... the generator stamp + the door check
- apple-ban.cookie .......... a stamped sample cookie
- test_apple_ban_cookie.py .. the tests (python3 test_apple_ban_cookie.py)
- CREDITS.txt, FCC-NOTICE.txt, COOKIE-CONSENT.txt


