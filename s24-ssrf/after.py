"""Fixed. The list, and not a step further than the address we have checked."""
import urllib.request

from common import No, serve
from hosts import check


class Stay(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise No("the store sends us to another address")


WE_STAY = urllib.request.build_opener(urllib.request.ProxyHandler({}), Stay)


def fetch(address):
    check(address)
    return WE_STAY.open(address, timeout=3).read(2000).decode()


if __name__ == "__main__":
    serve(fetch)
