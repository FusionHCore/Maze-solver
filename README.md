# Solving a maze using search algorithms

The program here assumes that there exists a starting (A) and ending point (B) and also the path from A to B

## DFS - Depth First Search
An algorithm which is based on the principle of stack(LIFO) to solve a maze, It is not an efficient way to solve a maze and checks any path until it finds a dead end.

## BFS - Breadth First Search
An algorithm which is based on FIFO - First In First Out approach, Unlike DFS it finds the shortest path in a maze.

## greedy-BFS 
h(n) - This is a called a heuristic function, we use it to find the shortest distance (ignoring barriers)

In greedy-BFS, we use h(n) to "estimate" if a path is near or distant compared to other paths, It does not guarentee that a path is closer but works most of the time. For example, if the goal is near to a path but another route gives a lower h(n) but later takes many turns to reach the goal (a longer path), in such case greedy-BFS will choose the inefficient path that shows lower h(n).

## A* (A star)
g(n) - This is called the path cost. It tracks the amount of steps taken to reach to a particular cell. 
g(n) + h(n) - A* algorithm is based on this formula. It is an addition to the greedy-BFS. Here, if we take a wrong path like in the example of greedy-BFS, the moment we take a wrong path and h(n) starts increasing due to long turns, A* will immediately switch to the shorter path. This happens because of the increment in h(n) when we take longer routes.