# Gomoku Five in a Row Game
DIRS=[(0,1),(1,0),(1,1),(1,-1)]
class Gomoku:
    def __init__(self,size=15):
        self.size=size;self.board=[["."]*size for _ in range(size)]
    def place(self,r,c,mark):
        if 0<=r<self.size and 0<=c<self.size and self.board[r][c]==".":
            self.board[r][c]=mark;return True
        return False
    def line_len(self,r,c,mark):
        best=1
        for dr,dc in DIRS:
            count=1
            for s in (1,-1):
                y,x=r+dr*s,c+dc*s
                while 0<=y<self.size and 0<=x<self.size and self.board[y][x]==mark:
                    count+=1;y+=dr*s;x+=dc*s
            best=max(best,count)
        return best
    def winner(self):
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c]!="." and self.line_len(r,c,self.board[r][c])>=5:
                    return self.board[r][c]
        return None
    def score_move(self,r,c,mark,opponent):
        self.board[r][c]=mark;mine=self.line_len(r,c,mark);self.board[r][c]="."
        self.board[r][c]=opponent;theirs=self.line_len(r,c,opponent);self.board[r][c]="."
        table={1:1,2:10,3:100,4:1000,5:100000}
        return table.get(mine,100000)+0.9*table.get(theirs,100000)
    def ai_move(self,mark="O",opponent="X"):
        best=None;best_score=-1
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c]==".":
                    s=self.score_move(r,c,mark,opponent)-0.01*(abs(r-7)+abs(c-7))
                    if s>best_score:best_score,best=s,(r,c)
        if best:self.place(best[0],best[1],mark)
        return best
if __name__=="__main__":
    g=Gomoku();g.place(7,7,"X")
    for turn in range(14):
        move=g.ai_move("O","X");print("O plays",move)
        if g.winner():break
        move=g.ai_move("X","O");print("X plays",move)
        if g.winner():break
    print("Winner:",g.winner() or "none yet")
    for row in g.board[3:12]:print(" ".join(row[3:12]))
