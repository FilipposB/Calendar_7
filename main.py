import re
from typing import Dict, Tuple


class Scenario:
    coordinates: Tuple[int, int] | None = None

    def __init__(self, scenario_id):
        self.scenario_id = scenario_id

    def resolve(self, all_scenarios: Dict[str, 'Scenario']) -> Tuple[int, int] | None:
        if self.coordinates:
            return self.coordinates
        return None

class IsAtScenario(Scenario):

    def __init__(self, scenario_id, x: int, y: int):
        super().__init__(scenario_id)
        self.coordinates = (x, y)


class IsFromScenario(Scenario):

    def __init__(self, scenario_id, diff_x: int, diff_y: int, target: str):
        super().__init__(scenario_id)
        self.diff_x = diff_x
        self.diff_y = diff_y
        self.target = target

    def resolve(self, all_scenarios: Dict[str, Scenario]) -> Tuple[int, int]:
        if self.coordinates:
            return self.coordinates

        target_coordinates = all_scenarios[self.target].resolve(all_scenarios)

        return (target_coordinates[0] + self.diff_x), (target_coordinates[1] + self.diff_y)


class IsBetweenScenario(Scenario):

    def __init__(self, scenario_id, target_a: str, target_b: str):
        super().__init__(scenario_id)
        self.target_a = target_a
        self.target_b = target_b

    def resolve(self, all_scenarios: Dict[str, Scenario]) -> Tuple[int, int]:
        if self.coordinates:
            return self.coordinates

        coordinates_a = all_scenarios[self.target_a].resolve(all_scenarios)
        coordinates_b = all_scenarios[self.target_b].resolve(all_scenarios)

        return int((coordinates_a[0] + coordinates_b[0]) / 2), int((coordinates_a[1] + coordinates_b[1]) / 2)


def find_scenario(scenario: str) -> Scenario:
    is_at = re.search(r'^(.+) is at (\d+),(\d+)', scenario)
    if is_at:
        return IsAtScenario(is_at.group(1), int(is_at.group(2)), int(is_at.group(3)))

    is_from = re.search(r'^(.+) is ([\\+-]\d+),([\\+-]\d+) from (.+)', scenario)
    if is_from:
        return IsFromScenario(is_from.group(1), int(is_from.group(2)), int(is_from.group(3)), is_from.group(4))

    is_between = re.search(r'^(.+) is between (.+) and (.+)', scenario)
    if is_between:
        return IsBetweenScenario(is_between.group(1), is_between.group(2), is_between.group(3))

    raise f'Error on {scenario}'


if __name__ == '__main__':
    with open('input.txt', 'r') as reader:
        input_file = reader.readlines()

    data: Dict[str, Scenario] = {}

    for scenario_line in input_file:
        scenario = find_scenario(scenario_line)
        data[scenario.scenario_id] = scenario

    print(data['SHOVEL'].resolve(data))
