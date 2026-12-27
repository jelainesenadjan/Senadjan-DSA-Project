"""Municipality Route Finder - Palo."""
from algorithms import bfs, dijkstra, route_length
from graph_data import GRAPH, MUNICIPALITY_NAME

LOCATIONS = list(GRAPH)

ALGORITHMS = {"1": ("BFS (fewest roads)", bfs),
              "2": ("Dijkstra (shortest distance)", dijkstra)}


def find_location(text):
    """Accept a list number or a name (any capitalization). None if unknown."""
    text = text.strip()
    if text.isdecimal() and 1 <= int(text) <= len(LOCATIONS):
        return LOCATIONS[int(text) - 1]
    for place in LOCATIONS:
        if place.lower() == text.lower():
            return place
    return None


def ask_location(prompt):
    while True:
        place = find_location(input(prompt))
        if place:
            return place
        print("Unknown location. Enter a number or name from the list.")


def ask_algorithm():
    print("Choose an algorithm:")
    for key, (name, _) in ALGORITHMS.items():
        print(f"  {key}. {name}")
    while True:
        choice = input("> ").strip()
        if choice in ALGORITHMS:
            return ALGORITHMS[choice]
        print("Please enter 1 or 2.")


def main():
    print(f"=== {MUNICIPALITY_NAME} Route Finder ===")
    while True:
        print("\nAvailable locations:")
        for number, place in enumerate(LOCATIONS, 1):
            print(f"  {number:2}. {place}")
        start = ask_location("Starting point: ")
        goal = ask_location("Destination: ")
        name, search = ask_algorithm()
        path = search(GRAPH, start, goal)
        if path is None:
            print(f"\nNo route exists from {start} to {goal}.")
        else:
            print(f"\nRoute found using {name}:")
            print(" -> ".join(path))
            print(f"Roads: {len(path) - 1} | Distance: {route_length(GRAPH, path)} m")
        if input("\nSearch again? (y/n): ").strip().lower() != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
