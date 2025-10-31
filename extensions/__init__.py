from flask import *
from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker

engine = create_engine("sqlite:///banco.db")
Session = sessionmaker(bind=engine)
session = Session()

app = Flask(__name__)
