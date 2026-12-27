import unittest

from algorithms import bfs, dijkstra, route_length
from graph_data import GRAPH
from main import LOCATIONS, find_location


class RouteTests(unittest.TestCase):
    def test_every_route_uses_real_roads(self):
        for start in LOCATIONS:
            for goal in LOCATIONS:
                for search in (bfs, dijkstra):
                    path = search(GRAPH, start, goal)
                    if path:
                        self.assertEqual((path[0], path[-1]), (start, goal))
                        for a, b in zip(path, path[1:]):
                            self.assertIn(b, GRAPH[a])

    def test_each_algorithm_is_optimal_in_its_own_way(self):
        for start in LOCATIONS[:-1]:
            for goal in LOCATIONS[:-1]:
                few, short = bfs(GRAPH, start, goal), dijkstra(GRAPH, start, goal)
                self.assertLessEqual(len(few), len(short))
                self.assertLessEqual(route_length(GRAPH, short),
                                     route_length(GRAPH, few) + 1e-9)

    def test_no_route(self):
        self.assertIsNone(bfs(GRAPH, "Municipal Hall", "Offshore Islet"))
        self.assertIsNone(dijkstra(GRAPH, "Municipal Hall", "Offshore Islet"))

    def test_same_start_and_goal(self):
        self.assertEqual(bfs(GRAPH, "MacArthur Landing Memorial", "MacArthur Landing Memorial"), ["MacArthur Landing Memorial"])
        self.assertEqual(dijkstra(GRAPH, "MacArthur Landing Memorial", "MacArthur Landing Memorial"), ["MacArthur Landing Memorial"])

    def test_input(self):
        self.assertEqual(find_location(" municipal hall "), "Municipal Hall")
        self.assertEqual(find_location("1"), "Municipal Hall")
        self.assertIsNone(find_location("Manila"))
        self.assertIsNone(find_location("99"))


if __name__ == "__main__":
    unittest.main()
