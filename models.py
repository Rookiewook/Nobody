
from sqlalchemy import Column, Integer, String, Text, ForeignKey, TIMESTAMP
from database import Base

class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(Text)
    starting_price = Column(Integer)
    deadline = Column(TIMESTAMP)

class Bid(Base):
    __tablename__ = "bids"
    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("items.id"))
    bidder_name = Column(String)
    timestamp = Column(TIMESTAMP)

class Winner(Base):
    __tablename__ = "winners"
    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("items.id"))
    winner_name = Column(String)
    selected_time = Column(TIMESTAMP)
