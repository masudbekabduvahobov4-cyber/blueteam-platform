import unittest
from btp.engine import detect
from btp.fim import compare
from btp.parsers import parse_ssh
from btp.web import parse_web, detect_web


def ssh(second, result="Failed"):
    line = (f"Dec 29 10:00:{second:02} lab sshd[1]: {result} password for root "
            "from 192.0.2.10 port 5000 ssh2")
    return parse_ssh(line, 2026)


class PlatformTest(unittest.TestCase):
    def test_brute_force_then_success(self):
        events = [ssh(i) for i in range(5)] + [ssh(9, "Accepted")]
        self.assertEqual([a.rule for a in detect(events)],
                         ["brute_force", "success_after_brute_force"])

    def test_sql_injection(self):
        line = ('192.0.2.50 - - [29/Dec/2026:10:00:05 +0500] '
                '"GET /i?id=1+UNION+SELECT+1 HTTP/1.1" 403 0 "-" "Mozilla/5.0"')
        self.assertEqual(detect_web([parse_web(line)])[0].rule, "sql_injection")

    def test_file_changes(self):
        alerts = compare({"a": "1"}, {"a": "2", "b": "3"})
        self.assertEqual([a.rule for a in alerts],
                         ["file_added: b", "file_modified: a"])


if __name__ == "__main__":
    unittest.main()
