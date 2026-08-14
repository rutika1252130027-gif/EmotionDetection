import unittest
from EmotionDetection.emotion_detection import emotion_detector


class TestEmotionDetector(unittest.TestCase):

    def test_emotion_detector(self):
        # Joy test
        res_1 = emotion_detector("I am glad this happened")
        self.assertEqual(res_1["dominant_emotion"], "joy")

        # Anger test
        res_2 = emotion_detector("I am really mad about this")
        self.assertEqual(res_2["dominant_emotion"], "anger")

        # Disgust test
        res_3 = emotion_detector("I feel disgusted just thinking about this")
        self.assertEqual(res_3["dominant_emotion"], "disgust")

        # Sadness test
        res_4 = emotion_detector("I am so sad about this")
        self.assertEqual(res_4["dominant_emotion"], "sadness")

        # Fear test
        res_5 = emotion_detector("I am really afraid that this will happen")
        self.assertEqual(res_5["dominant_emotion"], "fear")


if __name__ == "__main__":
    unittest.main()