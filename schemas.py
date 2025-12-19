from pydantic import BaseModel
from typing import List


class PollCreate(BaseModel):
    title: str
    options: List[str]


class PollOut(BaseModel):
    id: int
    title: str

    class Config:
        from_attributes = True


class VoteCreate(BaseModel):
    option_id: int
    voter_token: str
