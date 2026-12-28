"""No permission for anybody. The new panel does not work yet, and that is the safe start."""
from common import serve


def who_may_read(origin):
    return None


if __name__ == "__main__":
    serve(who_may_read)
