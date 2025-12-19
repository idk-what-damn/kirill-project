from sqlalchemy.orm import Session
from models import Poll, Option, Vote


def create_poll(db: Session, title: str, options: list[str]):
    poll = Poll(title=title)
    db.add(poll)
    db.commit()
    db.refresh(poll)

    for opt in options:
        db.add(Option(text=opt, poll_id=poll.id))

    db.commit()
    return poll


def has_voted(db: Session, poll_id: int, voter_token: str):
    return (
        db.query(Vote)
        .join(Option)
        .filter(Option.poll_id == poll_id, Vote.voter_token == voter_token)
        .first()
    )
