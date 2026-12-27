import sys
import unittest
from pathlib import Path
from unittest.mock import patch, Mock

sys.path.insert(
    0,
    str(Path(__file__).parent / "agensi_skill" / "scripts")
)

from call_travelai_api import call_travelai_api


class TestAgensiAPI(unittest.TestCase):

    @patch("call_travelai_api.requests.post")
    def test_missing_travel_plan(self, mock_post):
        response = Mock()
        response.status_code = 200
        response.json.return_value = {"message": "success"}
        response.raise_for_status.return_value = None

        mock_post.return_value = response

        with self.assertRaises(RuntimeError) as error:
            call_travelai_api({"destination": "Jaipur"})

        self.assertEqual(
            str(error.exception),
            "Invalid response from TravelAI backend."
        )
    @patch("call_travelai_api.requests.post")
    def test_successful_api_response(self, mock_post):
        response = Mock()
        response.status_code = 200
        response.json.return_value = {
            "travel_plan": "Jaipur 2-day itinerary"
        }
        response.raise_for_status.return_value = None

        mock_post.return_value = response

        result = call_travelai_api({
            "destination": "Jaipur",
            "days": 2,
            "budget": 10000,
            "travel_style": "Cultural",
            "interests": "History"
        })

        self.assertIn("travel_plan", result)
        self.assertEqual(
            result["travel_plan"],
            "Jaipur 2-day itinerary"
        )

if __name__ == "__main__":
    unittest.main(verbosity=2)