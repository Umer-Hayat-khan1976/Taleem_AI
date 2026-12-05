import json
import unittest

from tools.performance_tools import student_performance_analyzer
from tools.quiz_tools import quiz_evaluation_tool
from tools.tutor_tools import concept_explanation_framework, study_notes_generator


class LocalToolTests(unittest.TestCase):
    def test_concept_framework(self):
        result = concept_explanation_framework.run(topic="Machine Learning", academic_level="Beginner")
        self.assertIn("Machine Learning", result)

    def test_notes_tool(self):
        result = study_notes_generator.run(source_content="Neural networks learn patterns from data.")
        self.assertIn("Source points", result)

    def test_quiz_evaluation(self):
        result = quiz_evaluation_tool.run(
            answer_key_json=json.dumps({"0": "A", "1": "C"}),
            responses_json=json.dumps({"0": "A", "1": "B"}),
        )
        data = json.loads(result)
        self.assertEqual(data["correct"], 1)
        self.assertEqual(data["percentage"], 50.0)

    def test_performance_analysis(self):
        result = student_performance_analyzer.run(
            results_json=json.dumps([{"percentage": 50}, {"percentage": 70}])
        )
        data = json.loads(result)
        self.assertEqual(data["average_score"], 60.0)


if __name__ == "__main__":
    unittest.main()
