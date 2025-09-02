import unittest
from RSS import GiftExchangeSystem

class TestGiftExchangeSystem(unittest.TestCase):
    def setUp(self):
        self.system = GiftExchangeSystem()

    def test_add_person(self):
        self.system.add_person("Alice")
        self.assertIn("Alice", self.system.people)

    def test_add_relationship(self):
        self.system.add_person("Alice")
        self.system.add_person("Bob")
        self.system.add_relationship("Alice", "Bob")
        self.assertIn("Bob", self.system.relationships["Alice"])
        self.assertIn("Alice", self.system.relationships["Bob"])

    def test_generate_pairs_no_people(self):
        pairs = self.system.generate_pairs()
        self.assertEqual(pairs, [])

    def test_generate_pairs_single_person(self):
        self.system.add_person("Alice")
        pairs = self.system.generate_pairs()
        self.assertEqual(pairs, [])

    def test_generate_pairs_two_people(self):
        self.system.add_person("Alice")
        self.system.add_person("Bob")
        pairs = self.system.generate_pairs()
        self.assertEqual(len(pairs), 1)
        self.assertTrue(
            ("Alice", "Bob") in pairs or ("Bob", "Alice") in pairs
        )

    def test_generate_pairs_with_relationships(self):
        self.system.add_person("Alice")
        self.system.add_person("Bob")
        self.system.add_person("Charlie")
        self.system.add_relationship("Alice", "Bob")
        pairs = self.system.generate_pairs()
        for giver, receiver in pairs:
            self.assertNotEqual(giver, receiver)
            self.assertNotIn(receiver, self.system.relationships[giver])

    def test_generate_pairs_large_group(self):
        names = ["Alice", "Bob", "Charlie", "David", "Eve"]
        for name in names:
            self.system.add_person(name)
        pairs = self.system.generate_pairs()
        self.assertEqual(len(pairs), len(names))
        givers = {giver for giver, _ in pairs}
        receivers = {receiver for _, receiver in pairs}
        self.assertEqual(givers, set(names))
        self.assertEqual(receivers, set(names))

if __name__ == "__main__":
    unittest.main()
