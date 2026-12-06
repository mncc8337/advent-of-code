# idea:
# part 1
# find all the corners (has exactly 2 connections) and use BFS to traverse
# through the graph from each corners, record the distance while walking.
# since the graph is a square, its distance (manhattan distance)
# to every corner is the same. so just find the node with the same distance
# to every corner and we are done


def graph_add(graph, node, neighbors):
    if graph.get(node, None) is None:
        graph[node] = {
            "neighbors": set(),
            "distance": [],
        }

    for neighbor in neighbors:
        graph[node]["neighbors"].add(neighbor)
        if graph.get(neighbor, None) is None:
            graph[neighbor] = {
                "neighbors": set(),
                "distance": [],
            }
        graph[neighbor]["neighbors"].add(node)


graph = {}
corners = []

while True:
    inp = input()
    if inp == "done":
        break

    lst = inp.split('-')
    graph_add(graph, lst[0], lst[1].split(','))

for node, info in graph.items():
    if len(info["neighbors"]) == 2:
        corners.append(node)

queue = []
visited = set()
dist = {}
for corner in corners:
    visited.clear()
    queue.clear()
    dist.clear()
    queue.append(corner)
    visited.add(corner)
    dist[corner] = 0

    while len(queue) > 0:
        current_id = queue[0]
        current = graph[current_id]
        queue.pop(0)
        current["distance"].append(dist[current_id])

        for neighbor in current["neighbors"]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                dist[neighbor] = dist[current_id] + 1

for node, info in graph.items():
    if info["distance"][0] == info["distance"][1] == info["distance"][2] == info["distance"][3]:
        print("part1:", node)
        break
