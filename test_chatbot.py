"""Unit tests for the intent chatbot."""
import unittest
from chatbot import INTENTS, respond

class TestChatbot(unittest.TestCase):
    def test_greeting(self):
        self.assertIn(respond("hello there"), INTENTS["greeting"][1])

    def test_name(self):
        self.assertIn(respond("what is your name?"), INTENTS["name"][1])

    def test_weather(self):
        self.assertIn(respond("will it rain today"), INTENTS["weather"][1])

    def test_bye(self):
        self.assertIn(respond("goodbye"), INTENTS["bye"][1])

    def test_fallback(self):
        self.assertIn("didn't catch", respond("xyzzy plugh"))

if __name__ == "__main__":
    unittest.main()
