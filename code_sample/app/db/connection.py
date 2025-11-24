# Super simplified fake connection object
class Connection:
    def __init__(self):
        self._open = True

    def execute(self, query: str):
        if not self._open:
            raise RuntimeError("Connection closed")
        # Pretend to execute
        return f"result for {query}"

    def close(self):
        self._open = False
