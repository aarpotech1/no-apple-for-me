#!/usr/bin/env python3
"""Tests for the No Apple For Me. Run: python3 test_no_apple_for_me.py"""

import no_apple_for_me as ban


def main():
    passed = 0

    # 1. The generator stamps a dated ban cookie.
    name, value, header = ban.stamp(issued="2027-01-01")
    assert name == "no_apple_for_me"
    assert value == "banned:2027-01-01:apple-store-billing-block"
    assert header.startswith("no_apple_for_me=banned:2027-01-01")
    passed += 1

    # 2. The door turns the carrier away with the message.
    msg = ban.check("session=abc; no_apple_for_me=%s" % value)
    assert msg is not None and "BANNED AT THIS DOOR" in msg
    passed += 1

    # 3. A clean visitor passes.
    assert ban.check("session=abc123") is None
    assert ban.check("") is None
    assert ban.check(None) is None
    passed += 1

    # 4. A look-alike value does not trigger the ban.
    assert ban.check("no_apple_for_me=welcome") is None
    passed += 1

    # 5. The on/off switch: off means nobody is turned away.
    ban.ENABLED = False
    assert ban.check("no_apple_for_me=%s" % value) is None
    ban.ENABLED = True
    passed += 1

    print("ALL %d TESTS PASS" % passed)


if __name__ == "__main__":
    main()
