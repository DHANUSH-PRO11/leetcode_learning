from collections import deque
from typing import List
class Solution:
  def snakesAndLadders(self, board: List[List[int]]) -> int:
    n = len(board)
    adj = {}
    left = True
    sqr = 1
    for r in range(n - 1, -1, -1):
      if left:
        for c in range(n):
          adj[sqr] = board[r][c]
          sqr += 1
      else:
        for c in range(n - 1, -1, -1):
          adj[sqr] = board[r][c]
          sqr += 1
      left = not left
    visit = set()
    q = deque([1])
    move = 0
    while q:
      for _ in range(len(q)):
        curDist = q.popleft()
        if curDist == n * n:
          return move
        if curDist in visit:
          continue
        visit.add(curDist)
        for nei in range(1, 7):
          nxt = curDist + nei
          if nxt <= n * n:
            dest = adj[nxt] if adj[nxt] != -1 else nxt
            if dest not in visit:
              q.append(dest)
      move += 1
    return -1