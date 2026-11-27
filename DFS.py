maze = [
    ['A', '.', '#', '.', '.', '.', '.'],
    ['.', '.', '#', '.', '#', '#', '.'],
    ['#', '.', '.', '.', '.', '#', '.'],
    ['.', '.', '#', '#', '.', '#', '.'],
    ['.', '#', '.', '.', '.', '.', '.'],
    ['.', '#', '.', '#', '#', '#', '.'],
    ['.', '.', '.', '.', '.', '.', 'B']
]


class frontier:
    
    def __init__(self,state):
        self.state=state
        self.states_explored=[]
        self.available_states=[state]
        self.current_state = self.available_states[-1]

    def pop(self):
        self.current_state = self.available_states[-1]
        self.states_explored.append(self.current_state)
        self.available_states.remove(self.available_states[-1])
        self.available_states.extend(self.possible_states(self.current_state))

    def possible_states(self,state):
        temp_states=[] 
        moves=[(-1,0),(1,0),(0,-1),(0,1)]
        row=state[0]
        col=state[1]
        visited = {(s[0],s[1]) for s in self.states_explored}
        queued = {(s[0],s[1]) for s in self.available_states}
        for i,j in moves:
                new_row=row+i
                new_col=col+j
                if (0<=new_row<len(maze)
                     and 0<=new_col<len(maze[0])
                     and maze[new_row][new_col] in (".","B")
                     and (new_row,new_col) not in visited
                     and (new_row,new_col) not in queued):
                     temp_states.append((row+i,col+j,(row,col),maze[new_row][new_col]))    
        return temp_states 

    def backtrack(self,state):
         parent = state[2]
         while parent != None:
              row, col = parent
              if maze[row][col]==".":
                   maze[row][col]="+"
              parent = next(coord for x,y,coord,_ in self.states_explored if x==row and y==col)

f = frontier((0,0,None,"A"))
while f.current_state[-1] != "B":
    f.pop()
f.backtrack(f.current_state)
for row in maze:
    print(" ".join(row))