# agent.py
import random

class GreedyGridAgent:
    """A simple agent that tries to move around systematically to clear the grid."""

    def __init__(self):
        self.actions_pool = ['Up', 'Down', 'Left', 'Right']

    def sense_and_act(self, percept: dict) -> str:
        # If standing directly on food, or just wander / move towards coordinates
        pos = percept['agent_pos']
        # Simple heuristic or fallback random sweep
        return random.choice(self.actions_pool)


class SimpleReflexAgent:
    """A simple reflex agent using only current percepts and no memory."""

    def sense_and_act(self, percept: dict) -> str:
        if percept.get('food_here'):
            return 'Right'
        if percept.get('wall_ahead'):
            return 'Up'
        return 'Right'


class ModelBasedAgent:
    """A model-based agent that records percept history to avoid simple loops."""

    def __init__(self):
        self.visited_percepts = set()
        self.last_action = None
        self.last_percept = None

    def sense_and_act(self, percept: dict) -> str:
        current_state = (percept.get('wall_ahead'), percept.get('food_here'))

        if self.last_percept is not None and self.last_action is not None:
            self.visited_percepts.add((self.last_percept.get('wall_ahead'),
                                        self.last_percept.get('food_here'),
                                        self.last_action))

        if percept.get('food_here'):
            action = 'Right'
        elif percept.get('wall_ahead'):
            if (True, percept.get('food_here'), 'Left') in self.visited_percepts:
                action = 'Right'
            else:
                action = 'Left'
        else:
            if current_state in {(p[0], p[1]) for p in self.visited_percepts}:
                action = 'Up'
            else:
                action = 'Right'

        self.last_percept = percept.copy()
        self.last_action = action
        return action