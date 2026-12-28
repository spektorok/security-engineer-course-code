"""The same trick against four kinds of second step, and two ways around the strong one, lesson s05. Start shop.py first.

    python3 relay.py stolen       python3 relay.py owner
    python3 relay.py sms          python3 relay.py totp          python3 relay.py push
    python3 relay.py passkey      python3 relay.py downgrade     python3 relay.py support

There are three actors: Anna, a page that pretends to be the shop, and the shop itself.
The pretending page has one idea: whatever Anna gives it, it passes on to the shop at once.
Nothing here opens a page for other people: Anna is played by this file and the shop is shop.py on 127.0.0.1."""
import json
import sys
import time
import urllib.error
import urllib.request

import passkey
from shop import RP_ID, USER, totp

SHOP, FAKE = "http://shop.localhost:8805", "http://shop-login.localhost:8806"


def call(path, body=None, sid=None):
    ask = urllib.request.Request("http://127.0.0.1:8805" + path, json.dumps(body).encode() if body is not None else None)
    if sid:
        ask.add_header("Cookie", f"sid={sid}")
    try:
        with urllib.request.urlopen(ask) as reply:
            cookie = reply.headers.get("Set-Cookie", "")
            return reply.status, json.load(reply), cookie.partition("sid=")[2].partition(";")[0]
    except urllib.error.HTTPError as error:
        return error.code, json.load(error), ""


def say(who, text):
    print(f"{who:9} {text}", flush=True)


def finish(code, reply, sid, who="fake page"):
    if code != 200:
        say("shop", f"{code}: {reply['error']}")
        return say("RESULT", f"the {who} got nothing")
    say("shop", "200: welcome, anna. The session goes to whoever sent the request")
    say(who, f"opens the account with this session: {call('/account', sid=sid)[1]}")
    say("RESULT", f"the {who} got into Anna's account")


def password(factor):
    say("Anna", f"is on {FAKE} and types: anna / anna-test")
    say("fake page", f"passes it on to the shop, second step: {factor}")
    code, reply, _ = call("/password", {"name": "anna", "password": "anna-test", "factor": factor})
    if code != 200:
        finish(code, reply, "")
        sys.exit()
    return reply


def stolen_scene():
    """What any second step is good for: the password alone is no longer enough."""
    say("stranger", "knows Anna's password from an old leak and types it on the real shop")
    code, reply, _ = call("/password", {"name": "anna", "password": "anna-test", "factor": "sms"})
    say("shop", f"{code}: the password is right, now the code from the text message")
    right = call("/phone")[1]["sms"]
    say("phone", f"Anna's phone gets the code: {right}. The stranger does not see it")
    for guess in [f"{number:06}" for number in range(7) if f"{number:06}" != right][:6]:
        code, answer, sid = call("/second", {"ticket": reply["ticket"], "code": guess})
        say("stranger", f"guesses {guess}: {code} {answer.get('error', '')}")
    finish(code, answer, sid, who="stranger")


def code_scene(factor):
    ticket = password(factor)["ticket"]
    if factor == "sms":
        code = call("/phone")[1]["sms"]
        say("phone", f"text message from the real shop: {code}")
    else:
        code = totp(USER["totp"], int(time.time()) // 30)
        say("phone", f"the app with codes shows: {code}")
    say("Anna", f"types {code} on the fake page")
    say("fake page", "passes it on to the shop")
    finish(*call("/second", {"ticket": ticket, "code": code}))


def push_scene():
    reply = password("push")
    say("shop", f"shows the number {reply['number']} to whoever is signing in")
    say("fake page", f"draws the same number on its own screen: {reply['number']}")
    say("phone", "somebody is signing in. Type the number you see")
    say("Anna", f"sees {reply['number']} in front of her and types {reply['number']}")
    call("/phone", {"number": reply["number"]})
    finish(*call("/second", {"ticket": reply["ticket"]}))


def make_key(who="Anna"):
    key = passkey.Key(RP_ID)
    number = call("/passkey/new", {})[1]["challenge"]
    answer = key.answer("webauthn.create", number, SHOP, RP_ID)
    call("/passkey/save", {"password": "anna-test", "id": key.id, "publicKey": passkey.b64(key.public), "alg": -35, "answer": answer})
    say(who, f"makes a passkey on {SHOP}")
    return key


def owner_scene():
    """Anna herself, on the right address: she must get in before the fix and after it."""
    key = make_key()
    say("Anna", f"is on {SHOP} and types: anna / anna-test")
    reply = call("/password", {"name": "anna", "password": "anna-test", "factor": "passkey"})[1]
    say("shop", f"sign this number: {reply['challenge'][:12]}...")
    say("Anna", "touches the sensor, the key signs")
    answer = passkey.browser_sign([key], reply["challenge"], SHOP, RP_ID)
    code, body, sid = call("/second", {"ticket": reply["ticket"], "answer": answer})
    say("shop", f"{code}: welcome, {body.get('welcome')}")
    say("RESULT", f"Anna sees her account: {call('/account', sid=sid)[1]}")


def passkey_scene():
    key = make_key()
    reply = password("passkey")
    say("shop", f"sign this number: {reply['challenge'][:12]}...")
    say("fake page", "passes the number on to Anna's browser")
    try:
        passkey.browser_sign([key], reply["challenge"], FAKE, RP_ID)
    except PermissionError as error:
        say("browser", str(error))
    print()
    say("what if", "the browser were broken and let the key sign anyway?")
    answer = key.answer("webauthn.get", reply["challenge"], FAKE, RP_ID)
    finish(*call("/second", {"ticket": reply["ticket"], "answer": answer}))


def downgrade_scene():
    make_key()
    say("fake page", "says: your key does not work today, use a text message")
    code_scene("sms")


def support_scene():
    make_key()
    say("caller", "knows Anna's password and date of birth from old leaks")
    say("caller", "phones support: I am Anna, my phone is lost, please reset my second step")
    code, reply, _ = call("/support", {"name": "anna", "birthday": "1990-05-14"})
    if code != 200:
        say("support", reply["error"])
        say("phone", f"a call to Anna: {call('/phone')[1]['call']}")
        say("Anna", "no, it was not me")
        return say("RESULT", "the caller got nothing, and Anna knows somebody tried")
    say("support", f"the date is right, {reply['done']}")
    key = make_key("caller")
    challenge = call("/password", {"name": "anna", "password": "anna-test", "factor": "passkey"})[1]
    say("shop", f"sign this number: {challenge['challenge'][:12]}...")
    say("caller", "signs with their own key, on the right address")
    answer = key.answer("webauthn.get", challenge["challenge"], SHOP, RP_ID)
    finish(*call("/second", {"ticket": challenge["ticket"], "answer": answer}), who="caller")


SCENES = {"stolen": stolen_scene, "owner": owner_scene, "sms": lambda: code_scene("sms"), "totp": lambda: code_scene("totp"), "push": push_scene,
          "passkey": passkey_scene, "downgrade": downgrade_scene, "support": support_scene}
if len(sys.argv) != 2 or sys.argv[1] not in SCENES:
    sys.exit(__doc__)
call("/clean", {})
SCENES[sys.argv[1]]()
