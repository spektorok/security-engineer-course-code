"""The same five questions in two languages, lesson s10. It only reads: the signature is not checked here."""
import xml.etree.ElementTree as tree

ANSWER = """<Assertion xmlns="urn:oasis:names:tc:SAML:2.0:assertion">
  <Issuer>http://127.0.0.1:8081</Issuer>
  <Signature>...</Signature>
  <Subject><NameID>igor</NameID></Subject>
  <Conditions NotOnOrAfter="2026-12-26T18:00:00Z">
    <AudienceRestriction><Audience>planner</Audience></AudienceRestriction>
  </Conditions>
</Assertion>"""
said, ns = tree.fromstring(ANSWER), {"s": "urn:oasis:names:tc:SAML:2.0:assertion"}
print(ANSWER, "\n")
print(f"{'':14} {'ID token':10} SAML")
for question, claim, place in (("who made it", "iss", "Issuer"), ("whose", "sub", "NameID"), ("for whom", "aud", "Audience")):
    print(f"{question:14} {claim:10} {place} = {said.find('.//s:' + place, ns).text}")
print(f"{'until':14} {'exp':10} NotOnOrAfter = {said.find('.//s:Conditions', ns).get('NotOnOrAfter')}")
print(f"{'not changed':14} {'part 3':10} Signature")
