from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Poll(Base):
    __tablename__ = "polls"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    is_active = Column(Integer, default=1)

    options = relationship("Option", back_populates="poll")


class Option(Base):
    __tablename__ = "options"

    id = Column(Integer, primary_key=True)
    text = Column(String, nullable=False)
    poll_id = Column(Integer, ForeignKey("polls.id"))

    poll = relationship("Poll", back_populates="options")
    votes = relationship("Vote", back_populates="option")


class Vote(Base):
    __tablename__ = "votes"

    id = Column(Integer, primary_key=True)
    option_id = Column(Integer, ForeignKey("options.id"))
    voter_token = Column(String)

    option = relationship("Option", back_populates="votes")
