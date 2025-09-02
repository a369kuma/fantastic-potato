import random
from typing import List, Dict, Tuple, Set

class GiftExchangeSystem:
    def __init__(self):
        self.people = set()
        self.relationships = {}

    def add_person(self, name: str):
        if name not in self.people:
            self.people.add(name)
            self.relationships[name] = set()

    def add_relationship(self, person1: str, person2: str):
        if person1 in self.people and person2 in self.people:
            self.relationships[person1].add(person2)
            self.relationships[person2].add(person1)

    def generate_pairs(self) -> List[Tuple[str, str]]:
        people = list(self.people)

        if len(people) < 2:
            return []  # Not enough people to form pairs

        for _ in range(100):
            shuffled = people[:]
            random.shuffle(shuffled)
            assignments = []
            valid = True

            for giver, receiver in zip(people, shuffled):
                if giver == receiver or receiver in self.relationships[giver]:
                    valid = False
                    break
                assignments.append((giver, receiver))
            if valid:
                return assignments

        raise ValueError("Unable to generate valid pairs after 100 attempts")


