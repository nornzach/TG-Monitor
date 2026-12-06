from app.dashboard import _table_approximate_counts


class _FakeResult:
    def __init__(self, scalar_value=None, rows=None):
        self._scalar_value = scalar_value
        self._rows = rows or []

    def scalar_one(self):
        return self._scalar_value

    def all(self):
        return self._rows


class _FakeSession:
    def __init__(self, rows):
        self._rows = rows

    def execute(self, statement, params=None):
        if 'SELECT DATABASE()' in str(statement):
            return _FakeResult(scalar_value='tg_monitor')
        return _FakeResult(rows=self._rows)


def test_table_approximate_counts_handles_uppercase_mysql8_columns():
    # MySQL 8.0 information_schema returns uppercase TABLE_NAME / TABLE_ROWS by default.
    rows = [
        ('MESSAGES', 42),
        ('monitored_chats', None),
    ]
    counts = _table_approximate_counts(_FakeSession(rows), ['messages', 'monitored_chats'])

    assert counts == {'messages': 42, 'monitored_chats': 0}
