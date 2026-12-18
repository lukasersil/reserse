import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch
from urllib.error import URLError
from urllib.parse import parse_qs, urlsplit

from tools import crossref


class CrossrefTest(unittest.TestCase):
    def test_returned_records_are_not_total_matches(self):
        response = {
            "message": {
                "total-results": 247,
                "items": [
                    {
                        "DOI": "10.0000/example",
                        "title": ["Testovací publikace"],
                        "author": [{"name": "Výzkumná instituce"}],
                        "issued": {"date-parts": [[2024]]},
                    },
                    {"URL": "https://example.org/no-doi"},
                ],
            }
        }
        with patch.object(crossref, "urlopen", return_value=io.StringIO(json.dumps(response))) as open_url:
            result = crossref.search('transfer VŠ & "licence"', 2)

        request = open_url.call_args.args[0]
        self.assertEqual(
            parse_qs(urlsplit(request.full_url).query),
            {"query.bibliographic": ['transfer VŠ & "licence"'], "rows": ["2"]},
        )
        self.assertEqual(result["total_matches_reported"], 247)
        self.assertEqual(result["returned_records"], 2)
        self.assertEqual(result["records"][0]["authors"], ["Výzkumná instituce"])
        self.assertEqual(result["records"][0]["url"], "https://doi.org/10.0000/example")
        self.assertIsNone(result["records"][1]["doi"])

    def test_failure_does_not_report_an_empty_search_result(self):
        output = io.StringIO()
        errors = io.StringIO()
        with patch.object(crossref, "urlopen", side_effect=URLError("connection blocked")), redirect_stdout(output), redirect_stderr(errors):
            status = crossref.main(["technologický transfer"])

        self.assertEqual(status, 1)
        self.assertEqual(output.getvalue(), "")
        self.assertIn("vyhledávání se nepodařilo", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
