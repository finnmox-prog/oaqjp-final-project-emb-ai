"""Integration tests for Watson emotion detection."""
import unittest
from EmotionDetection import emotion_detector

class TestEmotionDetector(unittest.TestCase):
    """Verify dominant emotion for each category."""

    def test_emotions(self):
        """Check five representative inputs against the live Watson service."""
        examples = {
            "I am glad this happened": "joy",
            "I am really mad about this": "anger",
            "I feel disgusted just hearing about this": "disgust",
            "I am so sad about this": "sadness",
            "I am really afraid that this will happen": "fear",
        }
        for sentence, expected in examples.items():
            with self.subTest(sentence=sentence):
                self.assertEqual(emotion_detector(sentence)["dominant_emotion"], expected)

    def test_blank(self):
        """Verify blank input handling."""
        self.assertIsNone(emotion_detector("")["dominant_emotion"])

if __name__ == "__main__":
    unittest.main()
