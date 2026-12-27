# Municipality Route Finder: Palo, Leyte

A console app that finds routes between places in part of Palo, Leyte.

**Team:** Jelaine Senadjan, Ariane Garofil, Nashelle Jem Saludario, Ashley Villanobos

## How to run
Requires Python 3.8 or later. No extra libraries to install.

    python main.py
    python -m unittest -v

## Model and assumptions
- 18 locations (nodes) and 21 connections (edges).
- This is a simplified map. Connections and distances are estimates, not survey data.
- All roads are two-way. Traffic and one-way streets are ignored.
- Offshore Islet is a made-up test location. It has no road connection, so it demonstrates the "no route" case.

## Graph representation
A weighted, undirected graph stored as an adjacency list (a dictionary):
`graph[place][neighbor] = distance_in_metres`.

## Algorithms
**BFS** uses a queue and explores places one road at a time outward from the start.
It remembers each place's parent, then traces back from the destination.
It finds the route with the fewest roads and ignores distance.

**Dijkstra** repeatedly takes the unvisited place with the smallest known distance
and updates its neighbors when a shorter way is found.
It finds the shortest total distance. All distances must be non-negative.

## Testing
`test_routes.py` checks every start/destination pair for real roads, checks that BFS
never uses more roads than Dijkstra and Dijkstra is never longer than BFS, and covers
no route, same start and destination, and unknown input.

## Sample output

### BFS
```
Starting point: Municipal Hall
Destination: MacArthur Landing Memorial
Choose an algorithm:
  1. BFS (fewest roads)
  2. Dijkstra (shortest distance)
> 1

Route found using BFS (fewest roads):
Municipal Hall -> Town Plaza -> Bernard Reed Bridge -> Government Center -> MacArthur Landing Memorial
Roads: 4 | Distance: 8700 m

Search again? (y/n): n
Goodbye!
```

### Dijkstra
```
Starting point: Municipal Hall
Destination: MacArthur Landing Memorial
Choose an algorithm:
  1. BFS (fewest roads)
  2. Dijkstra (shortest distance)
> 2

Route found using Dijkstra (shortest distance):
Municipal Hall -> Town Plaza -> Bernard Reed Bridge -> Government Center -> Candahug Junction -> Red Beach -> MacArthur Landing Memorial
Roads: 6 | Distance: 7500 m

Search again? (y/n): n
Goodbye!
```

### No route
```
Starting point: Municipal Hall
Destination: Offshore Islet
Choose an algorithm:
  1. BFS (fewest roads)
  2. Dijkstra (shortest distance)
> 1

No route exists from Municipal Hall to Offshore Islet.

Search again? (y/n): n
Goodbye!
```

### Unknown location
```
Starting point: Manila
Unknown location. Enter a number or name from the list.
Starting point: Municipal Hall
Destination: Public Market
Choose an algorithm:
  1. BFS (fewest roads)
  2. Dijkstra (shortest distance)
> 2

Route found using Dijkstra (shortest distance):
Municipal Hall -> Town Plaza -> Palo Cathedral -> Public Market
Roads: 3 | Distance: 1500 m

Search again? (y/n): n
Goodbye!
```
