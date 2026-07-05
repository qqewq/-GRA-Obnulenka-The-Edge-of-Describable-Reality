"""
Demonstration of Gödel incompleteness using a simplified formal system.
The system defines a set of statements and a provability relation.
The Gödel sentence is constructed as the statement "This statement is not provable".
"""

class SimpleFormalSystem:
    def __init__(self):
        self.axioms = {"1+1=2", "2+2=4"}
        self.rules = [
            lambda s: s.replace("+", "-") if "+" in s else None,  # dummy rule
        ]
        self.proven = set()

    def prove(self, statement):
        # Simplified provability check
        if statement in self.axioms:
            self.proven.add(statement)
            return True
        # Check if any rule can produce the statement
        for rule in self.rules:
            result = rule(statement)
            if result and result in self.axioms:
                self.proven.add(statement)
                return True
        return False

    def godel_sentence(self):
        # "This statement is not provable"
        return "G: This statement is not provable."

if __name__ == "__main__":
    sys = SimpleFormalSystem()
    g = sys.godel_sentence()
    if sys.prove(g):
        print("System is inconsistent (proved the unprovable).")
    else:
        print(f"Gödel sentence '{g}' is true but not provable.")
