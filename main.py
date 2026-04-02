from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
from generator import generate_puzzle, solve_puzzle, find_conflicts
import random
    
app = FastAPI()


class PuzzleData(BaseModel):
    puzzle: list[int]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow all origins (fine for development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# A very simple hard-coded puzzle for now (we replace this later)
# sample_puzzle = [
#     5,3,0, 0,7,0, 0,0,0,
#     6,0,0, 1,9,5, 0,0,0,
#     0,9,8, 0,0,0, 0,6,0,

#     8,0,0, 0,6,0, 0,0,3,
#     4,0,0, 8,0,3, 0,0,1,
#     7,0,0, 0,2,0, 0,0,6,

#     0,6,0, 0,0,0, 2,8,0,
#     0,0,0, 4,1,9, 0,0,5,
#     0,0,0, 0,8,0, 0,7,9
# ]


@app.get("/new-puzzle")
def new_puzzle(difficulty: str = "medium"):
    puzzle = generate_puzzle(difficulty)
    return {"puzzle": puzzle}

@app.post("/solve")
def solve(puzzle_data: PuzzleData):
    solved = solve_puzzle(puzzle_data.puzzle)

    if solved is None:
        return {"solution": None, "status": "unsolvable"}

    return {"solution": solved, "status": "ok"}

@app.post("/validate")
def validate(puzzle_data: PuzzleData):
    conflicts = find_conflicts(puzzle_data.puzzle)

    return {
        "conflicts": conflicts,
        "status": "ok"
    }
