import unittest
from eventnaming import ALPHABET, RULES, suggest, validate


class NamingTests(unittest.TestCase):
    def test_examples(self):
        for text, part, expected in [
            ("  Mac   Aura ", None, "MAC AURA"),
            ("Mac Aura", "wheelboard", "MAC AURA WB"),
            ("Mac Aura XIP", "front", "MAC AURA XIP FRT"),
            ("AMP RACK", "rear", "AMP RACK REAR"),
            ("LED PANEL", "dolly", "LED PANEL DOLLY"),
            ("Power Distribution 125A", None, "PWR DIST 125A"),
            ("Wireless Receiver Rack", None, "WLS RX RACK"),
            ("Power 125A", None, "POWER 125A"),
            ("Power-X1 Controller", None, "POWER-X1 CTRL")]:
            self.assertEqual(suggest(text, part)["name"], expected)

    def test_accessories(self):
        for part, pair in RULES["suffixes"].items():
            self.assertEqual(suggest("A", part)["name"], "A " + pair[0])
            for suffix in pair:
                validate(suffix)

    def test_brand(self):
        result = suggest("Martin MAC Aura XIP", manufacturer="Martin")
        self.assertEqual(result, {"name": "MAC AURA XIP", "manufacturer_removed": True})
        self.assertFalse(suggest("Martin MAC Aura", manufacturer="Martin")["manufacturer_removed"])
        with self.assertRaises(ValueError):
            suggest("Martin MAC Aura XIP", manufacturer="Mar")

    def test_reject_loss(self):
        for name in ["Martin MAC Aura XIP", "Å", "ß", " ", "ABCDEFGHIJKLMNOPQ"]:
            with self.assertRaises(ValueError):
                suggest(name)
        with self.assertRaises(ValueError):
            suggest("1234567890123456", "front")

    def test_field(self):
        self.assertEqual(len(ALPHABET), 63)
        self.assertEqual(len(set(ALPHABET)), 63)
        validate("A"*16)
        for bad in ["a", "", " ", "Å", "A"*17]:
            with self.assertRaises(ValueError):
                validate(bad)

    def test_measurements(self):
        for value, key, label in [
            ("10", "metre", "10M"), ("125", "ampere", "125A"),
            ("1", "tonne", "1T"), ("32", "channel", "32CH"),
            ("12", "rack_unit", "12U"), ("1,50", "metre", "1.50M")]:
            self.assertEqual(suggest("A", measure=(value, key))["name"], "A " + label)
        self.assertEqual(suggest("Power Distribution", measure=("125", "ampere"))["name"],
                         "PWR DIST 125A")
        self.assertEqual(suggest("K2", "front", measure=("12", "rack_unit"))["name"],
                         "K2 12U FRONT")

    def test_invalid_measurements(self):
        for pair in [("1.5", "channel"), ("1", "ton"), ("10", "mA"),
                     ("1e3", "metre"), ("-1", "metre"), ("1,2.3", "ampere")]:
            with self.assertRaises(ValueError):
                suggest("A", measure=pair)
        with self.assertRaises(ValueError):
            suggest("ABCDEFGHIJKLMNOP", measure=("125", "ampere"))

    def test_metric_and_imperial(self):
        from eventnaming import measurement
        for key, suffix in {'millimetre': 'MM', 'centimetre': 'CM', 'kilometre': 'KM', 'inch': 'IN', 'foot': 'FT', 'yard': 'YD', 'mile': 'MI', 'kilogram': 'KG', 'pound': 'LB', 'short_ton': 'UST', 'long_ton': 'UKT'}.items():
            self.assertEqual(measurement("10", key), "10" + suffix)
        self.assertEqual(measurement("10", "meter"), "10M")
        self.assertEqual(suggest("M32", measure=("25", "foot"))["name"], "M32 25FT")
        suffixes = [rule["suffix"] for rule in RULES["measurements"].values()]
        self.assertEqual(len(suffixes), len(set(suffixes)))
