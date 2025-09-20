Solving the Traveling Salesman Problem (TSP) Using Greedy and Branch
 and Bound Approaches


 In this project, I implemented two distinct approaches to solve the Traveling Salesman Problem
 (TSP): the Greedy Algorithm and the Branch and Bound Algorithm.
 Greedy Approach
 The Greedy Algorithm begins by selecting city 0 as the starting point. From there, it iteratively
 selects the nearest unvisited city, thereby forming a path that connects all cities. The process
 continues until all cities have been visited, at which point the algorithm terminates. Although this
 approach is straightforward and can quickly produce a solution, it does not guarantee the
 optimal solution as it simply chooses the locally optimal path at each step without considering
 the overall tour.
 Branch and Bound Approach
 The second approach employed is the Branch and Bound Algorithm, which aims to find the
 optimal solution by systematically exploring the solution space while pruning suboptimal paths.
 The lower bound obtained from the Greedy Algorithm is used as the initial threshold in the
 Branch and Bound approach.
 The algorithm explores partial solutions and computes bounds to determine if a path is worth
 pursuing. If a partial solution's bound is lower than the current best known solution, the
 algorithm continues to explore that path; otherwise, it is discarded. This technique balances
 between a brute-force search and intelligent pruning, potentially yielding the optimal solution
 more efficiently.
 However, the effectiveness of the Branch and Bound method largely depends on the accuracy
 of the bound computation. If the bounds are set too low, the algorithm behaves like a brute-force
 search, making it inefficient. Conversely, if the bounds are too high, the algorithm may miss
 promising solutions. Improving the bound calculation formula is a key area for further research,
 as it can significantly impact the performance of the algorithm.
 Conclusion
 Both approaches were implemented and tested. The Greedy Algorithm provides a quick but not
 necessarily optimal solution, while the Branch and Bound approach, although more
 computationally intensive, has the potential to find the optimal solution by leveraging the initial
 greedy solution as a benchmark. Future work will focus on refining the bound calculation in the
 Branch and Bound method to strike a better balance between computational efficiency and
 solution accuracy