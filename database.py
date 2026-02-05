from sqlalchemy import create_engine ; # python application um database um connect pandradhuku

from sqlalchemy.orm import sessionmaker, declarative_base; # sessionmaker =class  (panna pora db ku session creat pandradhuku) , dec=base class(orm class indha base class kusa sendhu tha work seium)

from dotenv import load_dotenv; # loads env variable from a .env file(os methods)

import os;
load_dotenv() # for load

database_url=os.getenv("database_url") # to get value from loaded environment

#create database engine
engine= create_engine(database_url)

# idhu kudutha tha session maker ku epadi db a conet pananum nu
SessionLocal = sessionmaker(bind=engine, autoflush=False)

#idhu cl panuna base class kedaikum idha vechi tha orm model cls a extend panvom
Base = declarative_base(); 