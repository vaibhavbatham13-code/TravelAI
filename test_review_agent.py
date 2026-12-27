
import unittest
from unittest.mock import patch, MagicMock

from script4 import review_agent


def create_test_state():

    return {
        "destination": "Jaipur",
        "days": 3,
        "budget": 15000,

        "destination_plan": (
            "Visit Hawa Mahal, Amber Fort and City Palace."
        ),

        "itinerary_plan": """
Day 1: Visit Hawa Mahal.
Day 2: Visit Amber Fort.
Day 3: Visit City Palace.
""",

        "weather": "Sunny, temperature around 25°C.",

        "budget_plan": """
Accommodation: ₹6000
Food: ₹3000
Transportation: ₹3000
Activities: ₹3000

Estimated Trip Cost: ₹15000
Remaining Budget: ₹0
"""
    }


class TestReviewAgent(unittest.TestCase):

    @patch("script4.llm")
    def test_valid_travel_plan(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: PASSED"
        )

        state = create_test_state()
        result = review_agent(state)

        self.assertIn(
            "PYTHON VALIDATION:\nPASSED",
            result["final_plan"]
        )

    @patch("script4.llm")
    def test_missing_itinerary_day(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: PASSED"
        )

        state = create_test_state()

        # Correct state key: itinerary_plan
        state["itinerary_plan"] = """
Day 1: Visit Hawa Mahal.
Day 3: Visit City Palace.
"""

        result = review_agent(state)

        self.assertIn(
            "NEEDS ATTENTION",
            result["final_plan"]
        )

        self.assertIn(
            "Itinerary day mismatch",
            result["final_plan"]
        )
    @patch("script4.llm")
    def test_itinerary_budget_leakage(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: NEEDS ATTENTION"
        )

        state = create_test_state()

        state["itinerary_plan"] = """
        Day 1:
        Visit Amer Fort.
        Accommodation: ₹5000
        Food: ₹3000
        """

        result = review_agent(state)

        self.assertIn(
            "Unwanted budget estimates detected",
            result["final_plan"]
        )

    @patch("script4.llm")
    def test_total_budget_context_allowed(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: PASSED"
        )

        state = create_test_state()

        state["itinerary_plan"] = """
        Total Available Budget: ₹15000

        Day 1: Visit Amer Fort.
        Day 2: Explore City Palace.
        Day 3: Visit Albert Hall Museum.
        """

        result = review_agent(state)

        self.assertNotIn(
            "Unwanted budget estimates detected",
            result["final_plan"]
        )
    @patch("script4.llm")
    def test_budget_exceeded(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: PASSED"
        )

        state = create_test_state()
        state["budget"] = 10000

        state["budget_plan"] = """
Accommodation: ₹6000
Food: ₹3000
Transportation: ₹3000
Activities: ₹3000

Estimated Trip Cost: ₹15000
Remaining Budget: ₹-5000
"""

        result = review_agent(state)

        self.assertIn(
            "NEEDS ATTENTION",
            result["final_plan"]
        )

    @patch("script4.llm")
    def test_incorrect_remaining_budget(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: PASSED"
        )

        state = create_test_state()

        state["budget_plan"] = """
Accommodation: ₹6000
Food: ₹3000
Transportation: ₹3000
Activities: ₹3000

Estimated Trip Cost: ₹15000
Remaining Budget: ₹1000
"""

        result = review_agent(state)

        self.assertIn(
            "NEEDS ATTENTION",
            result["final_plan"]
        )

    @patch("script4.llm")
    def test_missing_budget_component(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: PASSED"
        )

        state = create_test_state()

        state["budget_plan"] = """
Food: ₹3000
Transportation: ₹3000
Activities: ₹3000

Estimated Trip Cost: ₹9000
Remaining Budget: ₹6000
"""

        result = review_agent(state)

        self.assertIn(
            "NEEDS ATTENTION",
            result["final_plan"]
        )

    @patch("script4.llm")
    def test_missing_weather(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: PASSED"
        )

        state = create_test_state()
        state["weather"] = ""

        result = review_agent(state)

        self.assertIn(
            "NEEDS ATTENTION",
            result["final_plan"]
        )

    @patch("script4.llm")
    def test_extra_destination_itinerary_detected(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: NEEDS ATTENTION"
        )

        state = create_test_state()
        state["days"] = 2

        state["destination_plan"] = """
        Recommended attractions:
        Amer Fort, Hawa Mahal and City Palace.

        Suggested 3-Day Cultural Itinerary:
        Day 1: Visit Amer Fort.
        Day 2: Visit Hawa Mahal.
        Day 3: Visit City Palace.
        """

        state["itinerary_plan"] = """
        Day 1: Visit Amer Fort.
        Day 2: Visit Hawa Mahal.
        """

        result = review_agent(state)

        self.assertIn(
            "Destination recommendations contain an itinerary",
            result["final_plan"]
        )

        self.assertIn(
            "NEEDS ATTENTION",
            result["final_plan"]
        )

    @patch("script4.llm")
    def test_destination_recommendations_without_extra_itinerary(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: PASSED"
        )

        state = create_test_state()
        state["days"] = 2

        state["destination_plan"] = """
        Recommended attractions:
        Amer Fort, Hawa Mahal and City Palace.

        Historical landmarks and cultural experiences
        suitable for the requested trip.
        """

        state["itinerary_plan"] = """
        Day 1: Visit Amer Fort.
        Day 2: Visit Hawa Mahal.
        """

        result = review_agent(state)

        self.assertNotIn(
            "Destination recommendations contain an itinerary",
            result["final_plan"]
        )

    @patch("script4.llm")
    def test_missing_destination(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: NEEDS ATTENTION"
        )

        state = create_test_state()
        state["destination"] = ""

        result = review_agent(state)

        self.assertIn(
            "Destination is missing.",
            result["final_plan"]
        )

        self.assertIn(
            "NEEDS ATTENTION",
            result["final_plan"]
        )


    @patch("script4.llm")
    def test_invalid_trip_duration(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: NEEDS ATTENTION"
        )

        state = create_test_state()
        state["days"] = 0

        result = review_agent(state)

        self.assertIn(
            "Invalid trip duration.",
            result["final_plan"]
        )

        self.assertIn(
            "NEEDS ATTENTION",
            result["final_plan"]
        )

    @patch("script4.llm")
    def test_invalid_budget(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: NEEDS ATTENTION"
        )

        state = create_test_state()
        state["budget"] = 0

        result = review_agent(state)

        self.assertIn(
            "Invalid travel budget.",
            result["final_plan"]
        )

        self.assertIn(
            "NEEDS ATTENTION",
            result["final_plan"]
        )

    @patch("script4.llm")
    def test_missing_destination_recommendations(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: NEEDS ATTENTION"
        )

        state = create_test_state()
        state["destination_plan"] = ""

        result = review_agent(state)

        self.assertIn(
            "Destination recommendations missing.",
            result["final_plan"]
        )

        self.assertIn(
            "NEEDS ATTENTION",
            result["final_plan"]
        )

    @patch("script4.llm")
    def test_missing_itinerary(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: NEEDS ATTENTION"
        )

        state = create_test_state()
        state["itinerary_plan"] = ""

        result = review_agent(state)

        self.assertIn(
            "Itinerary information missing.",
            result["final_plan"]
        )

        self.assertIn(
            "NEEDS ATTENTION",
            result["final_plan"]
        )

    @patch("script4.llm")
    def test_missing_estimated_trip_cost(self, mock_llm):
            mock_llm.invoke.return_value = MagicMock(
                content="QUALITY STATUS: NEEDS ATTENTION"
            )

            state = create_test_state()

            state["budget_plan"] = """
    Accommodation: ₹6000
    Food: ₹3000
    Transportation: ₹3000
    Activities: ₹3000
    Remaining Budget: ₹0
    """

            result = review_agent(state)

            self.assertIn(
                "Could not verify estimated trip cost.",
                result["final_plan"]
            )

            self.assertIn(
                "NEEDS ATTENTION",
                result["final_plan"]
            )

    @patch("script4.llm")
    def test_missing_remaining_budget(self, mock_llm):
        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: NEEDS ATTENTION"
        )

        state = create_test_state()

        state["budget_plan"] = """
    Accommodation: ₹6000
    Food: ₹3000
    Transportation: ₹3000
    Activities: ₹3000

    Estimated Trip Cost: ₹15000
    """

        result = review_agent(state)

        self.assertIn(
            "Remaining budget information missing.",
            result["final_plan"]
        )

        self.assertIn(
            "NEEDS ATTENTION",
            result["final_plan"]
        )

    @patch("script4.llm")
    def test_incorrect_budget_component_total(self, mock_llm):
            mock_llm.invoke.return_value = MagicMock(
                content="QUALITY STATUS: NEEDS ATTENTION"
            )

            state = create_test_state()

            state["budget_plan"] = """
    Accommodation: ₹6000
    Food: ₹3000
    Transportation: ₹3000
    Activities: ₹1000

    Estimated Trip Cost: ₹15000
    Remaining Budget: ₹0
    """

            result = review_agent(state)

            self.assertIn(
                "Budget components do not match estimated trip cost.",
                result["final_plan"]
            )

            self.assertIn(
                "NEEDS ATTENTION",
                result["final_plan"]
            )


    @patch("script4.llm")
    def test_missing_budget_information(self, mock_llm):

        mock_llm.invoke.return_value = MagicMock(
            content="QUALITY STATUS: NEEDS ATTENTION"
        )

        state = create_test_state()
        state["budget_plan"] = ""

        result = review_agent(state)

        self.assertIn(
            "Budget information missing.",
            result["final_plan"]
        )

        self.assertIn(
            "NEEDS ATTENTION",
            result["final_plan"]
        )

        mock_llm.invoke.assert_not_called()

    @patch("script4.llm")
    def test_gemini_api_failure(self, mock_llm):

        mock_llm.invoke.side_effect = Exception(
            "Gemini API unavailable"
        )

        state = create_test_state()
        result = review_agent(state)

        self.assertIn(
            "Python validation was still performed.",
            result["final_plan"]
        )

        self.assertIn(
            "PYTHON VALIDATION:\nPASSED",
            result["final_plan"]
        )

        self.assertIn(
            "AI review unavailable:",
            result["final_plan"]
        )

if __name__ == "__main__":
    unittest.main(verbosity=2)
