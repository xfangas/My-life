"""
COMP 1023 Lab 8: Maze Pathfinding
Student Implementation File

Instructions:
- Implement the three TODO functions below
- DO NOT modify function signatures
- You may add helper functions if needed
- Test your code using maze_tester.py (GUI)
"""

# Direction for reference
DIRECTIONS = ['R', 'L', 'U', 'D']
DELTA = [[1, 0], [-1, 0], [0, -1], [0, 1]]

def parse_maze(maze):
    '''
    Task 1: Parse the maze to extract start, end, and teleporter pairs.
    
    Parameters:
        maze: 2D list of single characters
    
    Returns:
        tuple: (start, end, teleport_info)
            - start: list [x, y] coordinate of 'S'
            - end: list [x, y] coordinate of 'E'  
            - teleport_info: list of information list of paired teleporters, within the format:
                [ ['A', [x1, y1], [x2, y2]], ['B', [x3, y3], [x4, y4]], ...]

    Example:
        maze = [
            ['#', '#', '#', '#'],
            ['#', 'S', 'A', '#'],
            ['#', '1', '2', '#'],
            ['#', 'A', 'E', '#'],
            ['#', '#', '#', '#']
        ]
        Returns: ([1, 1], [2, 3], [['A', [2, 1], [1, 3]]])
    '''
    # TODO: Implement this function
    stt=False
    for i in range(len(maze)):
        for m in range(len(maze[i])):
            if maze[i][m]=='S':
                start=[m,i]
                stt=True
                break
        if stt:
            break
    sttt=False
    for n in range(len(maze)):
        for k in range(len(maze[n])):
            if maze[n][k]=='E':
                end=[k,n]
                sttt=True
                break
        if sttt:
            break
    lst=[]
    letters=['A','B','C','D','F','G','H','I','J','K','L','M','N','O','P','Q','R','T','U','V','W','X','Y','Z']
    for letter in letters:
        for j in range(len(maze)):
            for q in range(len(maze[j])):
                if maze[j][q]==letter:
                    checking=False
                    for sublst in lst:
                        if sublst[0]==letter:
                            sublst.append([q,j])
                            checking=True
                    if not checking:
                        lst.append([letter,[q,j]])
    for g in lst:
        if len(g)!=3:
            lst.remove(g)
    teleport_info=lst
    return start,end,teleport_info



    

def dfs_helper_shortest(maze, end, teleport_info, height, width,
                        current_pos, current_path, visited):
    """
    Task 2: DFS helper recursive function for finding the Shortest Path.

    Parameters:
        maze: 2D list of characters
        end: list [x, y] target position
        teleport_info: [['A', [x1, y1], [x2, y2]], ...]
        height, width: maze dimensions
        current_pos: list [x, y]
        current_path: list of direction chars
        visited: list of positions [x, y] that have been visited

    Return:
        - best_path: list of direction chars for the best path (with lowest steps)
                     that could lead to the end position found in this branch,
                     or empty list if path has not been found
        - example: ['R', 'D', 'L', ...]      
    """

    # Base case: in this branch, we have reached the end position
    # this path is apparently the best path found in this branch
    if current_pos == end:
        return current_path[:]
    best_path = []
    import copy
    restore_visited=copy.deepcopy(visited)
    restore_path=current_path[:]  
    for direction in DIRECTIONS:
        next_pos = None
        delta = DELTA[DIRECTIONS.index(direction)]

        # TODO: Calculate next_pos using delta
        # ------- Modify the line below -------
        dx,dy=delta
        next_pos=[current_pos[0]+dx,current_pos[1]+dy]
        # ------- Modify the line above -------

        # TODO: Validate if next_pos is within bounds, not a wall, and not visited
        # ------- Modify the line below -------
        x,y=next_pos
        if x+1>width or y+1>height:
            continue
        if maze[y][x]=='#':
            continue
        vv=False
        for visited_pos in visited:
            if x==visited_pos[0] and y==visited_pos[1]:
                vv=True
                break
        if vv:
            continue 

        # ------- Modify the line above -------

        # TODO: Handle teleporter if next_pos is a teleporter, update next_pos accordingly
        #       and validate if the teleported position is visited again if teleported
        # ------- Modify the line below -------
        final_pos=next_pos
        bk=False
        for t in teleport_info:
            if [x,y] in t:
                if [x,y]==t[1]:
                    for p in visited:
                        if t[2]==p:
                            bk=True
                            break
                    else:
                        final_pos=t[2]
                else:
                    for r in visited:
                        if t[1]==r:
                            bk=True
                            break
                    else:
                        final_pos=t[1]
                break           
        if bk:
            continue        
        # ------- Modify the line above ---------

        # TODO: Update visited and current_path, prepare for recursive call
        # ------- Modify the line below -------
        visited.append(next_pos)
        visited.append(final_pos)
        next_pos=final_pos
        current_path.append(direction)
        # ------- Modify the line above -------

        path = dfs_helper_shortest(maze, end, teleport_info, height, width, 
                                   next_pos, current_path, visited)
        
        if path:
            if (not best_path) or (len(path) < len(best_path)):
                best_path = path

        # TODO: Backtrack - undo changes to visited and current_path
        # ------- Modify the line below -------
        current_path=restore_path[:]
        visited=copy.deepcopy(restore_visited)
        # ------- Modify the line above -------

    return best_path

def dfs_helper_max_score(maze, end, teleport_info, height, width,
                         current_pos, current_path, current_score, visited):
    """
    Task 3: DFS helper recursive function for finding the Maximum Score.

    Parameters:
        maze: 2D list of characters
        end: list [x, y] target position
        teleport_info: [['A', [x1, y1], [x2, y2]], ...]
        height, width: maze dimensions
        current_pos: list [x, y]
        current_path: list of direction chars
        current_score: integer, total score accumulated so far
        visited: list of positions [x, y] that have been visited
    
    Return:
        tuple (best_path, max_score):
        - best_path: list of direction chars for the best path (with maximum score)
                     that could lead to the end position found in this branch,
                     or empty list if path has not been found
            - example: ['R', 'D', 'L', ...]
        - max_score: integer, total score of the best_path found,
                     or 0 if no path has been found

    Since the structure is similar to Task 2, we will not provide detailed comments here.
    """

    # TODO: Handle the base case of this function
    # ------- Modify the line below -------
    if current_pos==end:
        return current_path[:],current_score
    best_path=[]
    max_score=0
    restore_score=current_score
    # ------- Modify the line above -------
    for direction in DIRECTIONS:
        x,y=current_pos
        dx,dy=DELTA[DIRECTIONS.index(direction)]
        new_x,new_y=x+dx,y+dy
        next_pos=[new_x,new_y]
        if not (0<=new_x<=width-1 and 0<=new_y<=height-1):
            continue
        elif maze[new_y][new_x]=='#':
            continue
        elif next_pos in visited:
            continue
        elif maze[new_y][new_x].isupper and 'A'<=maze[new_y][new_x]<='Z' and len(maze[new_y][new_x])==1:
            for pair in teleport_info:
                if next_pos in pair[1:]:
                    next_pos=pair[1] if next_pos==pair[2] else pair[2]
                    break
        if next_pos in visited:
            continue
            
    
        # ------- Modify the line above -------

        # TODO: Update parameters, do recursive call
        # ------- Modify the line below -------
        current_path.append(direction)
        visited.append(next_pos)
        if maze[new_y][new_x].isdigit():
            current_score+=int(maze[new_y][new_x])
        path,score=dfs_helper_max_score(maze, end, teleport_info, height, width,
                         next_pos, current_path, current_score, visited)
        if path:
            if score>=max_score:
                best_path=path
                max_score=score
        visited.pop()
        current_path.pop()
        current_score=restore_score
    return best_path,max_score


        

        # ------- Modify the line above -------

        # TODO: Update the best path and maximum score, and do the backtracking
        # ------- Modify the line below -------
        
        # ------- Modify the line above -------

    

def find_shortest_path_dfs(maze, start, end, teleport_info):
    '''
    Utilize your implemented function to find the shortest path from start to end.
    Already implemented, no need to modify.
    '''
    
    height = len(maze)
    width = len(maze[0])
    
    initial_visited = [start]
    best_solution = dfs_helper_shortest(maze, end, teleport_info, height, width,
                                        start, [], initial_visited)

    if best_solution:
        return (True, best_solution, len(best_solution))
    else:
        return (False, [], None)

def find_max_score_path(maze, start, end, teleport_info):
    '''
    Utilize your implemented function to find the maximum score path from start to end.
    Already implemented, no need to modify.
    '''

    height = len(maze)
    width = len(maze[0])
    
    initial_visited = [start]
    best_solution, max_score = dfs_helper_max_score(maze, end, teleport_info, height, width,
                                                    start, [], 0, initial_visited)
    
    found = bool(best_solution)
    return (found, best_solution, max_score)