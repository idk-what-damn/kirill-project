from fastapi import FastAPI, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base, Poll, Option, Vote
from schemas import PollCreate, VoteCreate
import crud

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Voting API")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/polls")
def create_poll(data: PollCreate, db: Session = Depends(get_db)):
    poll = crud.create_poll(db, data.title, data.options)
    return {"id": poll.id, "title": poll.title}


@app.get("/polls")
def get_active_polls(db: Session = Depends(get_db)):
    return db.query(Poll).filter(Poll.is_active == 1).all()


@app.post("/vote")
def vote(data: VoteCreate, db: Session = Depends(get_db)):
    option = db.query(Option).get(data.option_id)
    if not option:
        raise HTTPException(404, "Option not found")

    if crud.has_voted(db, option.poll_id, data.voter_token):
        raise HTTPException(400, "You already voted")

    vote = Vote(option_id=data.option_id, voter_token=data.voter_token)
    db.add(vote)
    db.commit()

    return {"status": "vote accepted"}


@app.get("/polls/{poll_id}/results")
def poll_results(poll_id: int, db: Session = Depends(get_db)):
    options = db.query(Option).filter(Option.poll_id == poll_id).all()

    total_votes = sum(len(o.votes) for o in options)
    results = []

    for o in options:
        percent = (len(o.votes) / total_votes * 100) if total_votes else 0
        results.append({"option": o.text, "percent": round(percent, 2)})

    return results
