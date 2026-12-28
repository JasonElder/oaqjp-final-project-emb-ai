"""
Create and run unit tests for my final project against my emotion_detector function
Comments added for meeting pylint requirements
"""
import unittest
from EmotionDetection import emotion_detector

class TestEmotionDetection(unittest.TestCase):
    """"This is for running unit tests specifically against my emtion_detector method"""

    def test_emotion_detection(self):
        """Handles 6 different emtion detection responses"""
        result_1 = emotion_detector("I am glad this happened")
        self.assertEqual(result_1['Response'][0]['dominant_emotion'], 'joy')
        result_2 = emotion_detector("I am really mad about this")
        self.assertEqual(result_2['Response'][0]['dominant_emotion'], 'anger')
        result_3 = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(result_3['Response'][0]['dominant_emotion'], 'disgust')
        result_4 = emotion_detector("I am so sad about this")
        self.assertEqual(result_4['Response'][0]['dominant_emotion'], 'sadness')
        result_5 = emotion_detector("I am really afraid that this will happen")
        self.assertEqual(result_5['Response'][0]['dominant_emotion'], 'fear')
        result_6 = emotion_detector("")
        self.assertEqual(result_6['Message'], "Invalid text! Please try again!")

unittest.main()
