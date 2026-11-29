def load_maze(maze_file):
    with open(maze_file) as f:
        return [list(line.rstrip("\n")) for line in f if line.strip()]

def man_distance(state,goal):
     x1,y1 = state[:2]
     x2,y2 = goal
     return (abs(x2-x1)+abs(y2-y1))

def find_start(maze):
    for row_index, row in enumerate(maze):
        for col_index,goal in enumerate(row):
            if goal == "A":
                return (row_index,col_index)

def find_goal(maze):
    for row_index, row in enumerate(maze):
        for col_index,goal in enumerate(row):
            if goal == "B":
                return (row_index,col_index)

class frontier:
    
    def __init__(self,state,maze):
        self.maze=maze
        self.start=start
        self.goal=find_goal(self.maze)
        self.state=state
        self.states_explored=[]
        self.available_states=[state]
        self.current_state = self.available_states[-1]

    def pop(self):
        self.current_state = min(self.available_states,key = lambda x:x[3]+x[4])
        self.states_explored.append(self.current_state)
        self.available_states.remove(self.current_state)
        self.available_states.extend(self.possible_states(self.current_state))

    def possible_states(self,state):
        temp_states=[] 
        moves=[(-1,0),(1,0),(0,-1),(0,1)]
        row=state[0]
        col=state[1]
        parent_path_cost = state[4]
        visited = {(s[0],s[1]) for s in self.states_explored}
        queued = {(s[0],s[1]) for s in self.available_states}
        for i,j in moves:
                new_row=row+i
                new_col=col+j
                if (0<=new_row<len(self.maze)
                     and 0<=new_col<len(maze[0])
                     and self.maze[new_row][new_col] in (".","B")
                     and (new_row,new_col) not in visited
                     and (new_row,new_col) not in queued):
                     maze_value=self.maze[new_row][new_col]
                     pathCost = parent_path_cost + 1
                     temp_states.append((new_row,new_col,(row,col),man_distance((new_row,new_col),self.goal),pathCost,maze_value)) #added the manhatten distance of the possible state itself  
        return temp_states 

    def backtrack(self,state):
         parent = state[2]
         while parent != None:
              row, col = parent
              if self.maze[row][col]==".":
                   self.maze[row][col]="+"
              parent = next(coord for (x,y,coord,_,_,_) in self.states_explored if x==row and y==col)

maze = load_maze("maze.txt")
goal = find_goal(maze)
start=find_start(maze)

f = frontier((start[0],start[1],None,man_distance(start,goal),0,"A"),maze)
while f.current_state[-1] != "B":
    f.pop()
f.backtrack(f.current_state)
for row in maze:
    print(" ".join(row))