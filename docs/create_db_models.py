# using resolved_model self.resolved_model FIXME
# created from response, to create create_db_models.sqlite, with test data
#    that is used to create project
# should run without error in manager 
#    if not, check for decimal, indent, or import issues

import decimal
import logging
import sqlalchemy
from sqlalchemy.sql import func 
from decimal import Decimal
from logic_bank.logic_bank import Rule
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, Date, DateTime, Numeric, Boolean, Text, DECIMAL
from sqlalchemy.types import *
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped
from datetime import date   
from datetime import datetime
from typing import List


logging.getLogger('sqlalchemy.engine.Engine').disabled = True  # remove for additional logging

Base = declarative_base()  # from system/genai/create_db_models_inserts/create_db_models_prefix.py


from sqlalchemy.dialects.sqlite import *

class Animal(Base):
    """description: Represents animals in the zoo with basic attributes"""
    __tablename__ = 'animal'
    Id = Column(Integer, primary_key=True, autoincrement=True)
    Name = Column(String)
    Species = Column(String)
    BirthDate = Column(Date)
    HabitatId = Column(Integer, ForeignKey('habitat.id'))
    ZookeeperId = Column(Integer, ForeignKey('zookeeper.id'))

class Zookeeper(Base):
    """description: Represents the zookeepers working at the zoo"""
    __tablename__ = 'zookeeper'
    Id = Column(Integer, primary_key=True, autoincrement=True)
    Name = Column(String)
    EmploymentDate = Column(Date)
    PhoneNumber = Column(String)

class Habitat(Base):
    """description: Represents the various habitats in the zoo"""
    __tablename__ = 'habitat'
    Id = Column(Integer, primary_key=True, autoincrement=True)
    Name = Column(String)
    Type = Column(String)
    Location = Column(String)

class Feed(Base):
    """description: Represents the various types of feed available for animals"""
    __tablename__ = 'feed'
    Id = Column(Integer, primary_key=True, autoincrement=True)
    Name = Column(String)
    Type = Column(String)

class FeedingSchedule(Base):
    """description: Links animals to feeding times and feed types"""
    __tablename__ = 'feeding_schedule'
    Id = Column(Integer, primary_key=True, autoincrement=True)
    AnimalId = Column(Integer, ForeignKey('animal.id'))
    FeedId = Column(Integer, ForeignKey('feed.id'))
    Time = Column(DateTime)

class Veterinarian(Base):
    """description: Represents veterinarians assigned to the zoo"""
    __tablename__ = 'veterinarian'
    Id = Column(Integer, primary_key=True, autoincrement=True)
    Name = Column(String)
    Specialty = Column(String)

class Visit(Base):
    """description: Tracks veterinarian visits for animals"""
    __tablename__ = 'visit'
    Id = Column(Integer, primary_key=True, autoincrement=True)
    Date = Column(Date)
    AnimalId = Column(Integer, ForeignKey('animal.id'))
    VeterinarianId = Column(Integer, ForeignKey('veterinarian.id'))

class Ticket(Base):
    """description: Represents tickets purchased by visitors"""
    __tablename__ = 'ticket'
    Id = Column(Integer, primary_key=True, autoincrement=True)
    VisitorName = Column(String)
    PurchaseDate = Column(Date)
    ValidityStartDate = Column(Date)
    ValidityEndDate = Column(Date)

class Visitor(Base):
    """description: Represents visitors to the zoo"""
    __tablename__ = 'visitor'
    Id = Column(Integer, primary_key=True, autoincrement=True)
    Name = Column(String)
    Age = Column(Integer)
    TicketId = Column(Integer, ForeignKey('ticket.id'))

class Exhibit(Base):
    """description: Represents different exhibitions within the zoo"""
    __tablename__ = 'exhibit'
    Id = Column(Integer, primary_key=True, autoincrement=True)
    Name = Column(String)
    Theme = Column(String)
    OpenDate = Column(Date)
    HabitatId = Column(Integer, ForeignKey('habitat.id'))

class Sponsorship(Base):
    """description: Defines sponsorships for animals by companies"""
    __tablename__ = 'sponsorship'
    Id = Column(Integer, primary_key=True, autoincrement=True)
    CompanyName = Column(String)
    Amount = Column(DECIMAL)
    AnimalId = Column(Integer, ForeignKey('animal.id'))

class Employee(Base):
    """description: Represents zoo employees not categorized as zookeepers"""
    __tablename__ = 'employee'
    Id = Column(Integer, primary_key=True, autoincrement=True)
    Name = Column(String)
    Department = Column(String)
    JoinDate = Column(Date)


# end of model classes


try:
    
    
    # ALS/GenAI: Create an SQLite database
    import os
    mgr_db_loc = True
    if mgr_db_loc:
        print(f'creating in manager: sqlite:///system/genai/temp/create_db_models.sqlite')
        engine = create_engine('sqlite:///system/genai/temp/create_db_models.sqlite')
    else:
        current_file_path = os.path.dirname(__file__)
        print(f'creating at current_file_path: {current_file_path}')
        engine = create_engine(f'sqlite:///{current_file_path}/create_db_models.sqlite')
    Base.metadata.create_all(engine)
    
    
    Session = sessionmaker(bind=engine)
    session = Session()
    
    # ALS/GenAI: Prepare for sample data
    
    
    session.commit()
    animal_1 = Animal(Name="Lion A", Species="Lion", BirthDate=date(2015, 6, 3), HabitatId=1, ZookeeperId=1)
    animal_2 = Animal(Name="Tiger B", Species="Tiger", BirthDate=date(2014, 8, 1), HabitatId=2, ZookeeperId=2)
    animal_3 = Animal(Name="Panda C", Species="Panda", BirthDate=date(2016, 3, 15), HabitatId=3, ZookeeperId=3)
    animal_4 = Animal(Name="Elephant D", Species="Elephant", BirthDate=date(2013, 1, 22), HabitatId=4, ZookeeperId=4)
    zookeeper_1 = Zookeeper(Name="John Doe", EmploymentDate=date(2010, 5, 12), PhoneNumber="123-456-7890")
    zookeeper_2 = Zookeeper(Name="Jane Smith", EmploymentDate=date(2012, 7, 19), PhoneNumber="321-654-0987")
    zookeeper_3 = Zookeeper(Name="Emily Evans", EmploymentDate=date(2015, 11, 2), PhoneNumber="213-546-8790")
    zookeeper_4 = Zookeeper(Name="Michael Brown", EmploymentDate=date(2017, 4, 6), PhoneNumber="321-987-6543")
    habitat_1 = Habitat(Name="Savannah", Type="Outdoor", Location="Zone A")
    habitat_2 = Habitat(Name="Jungle", Type="Indoor", Location="Zone B")
    habitat_3 = Habitat(Name="Arctic", Type="Climate Controlled", Location="Zone C")
    habitat_4 = Habitat(Name="Wetlands", Type="Outdoor", Location="Zone D")
    feed_1 = Feed(Name="Beef", Type="Carnivore")
    feed_2 = Feed(Name="Bamboo", Type="Herbivore")
    feed_3 = Feed(Name="Fruits", Type="Omnivore")
    feed_4 = Feed(Name="Grains", Type="Herbivore")
    feeding_schedule_1 = FeedingSchedule(AnimalId=1, FeedId=1, Time=datetime(2023, 11, 12, 10, 30))
    feeding_schedule_2 = FeedingSchedule(AnimalId=2, FeedId=2, Time=datetime(2023, 11, 12, 14, 0))
    feeding_schedule_3 = FeedingSchedule(AnimalId=3, FeedId=3, Time=datetime(2023, 11, 12, 9, 30))
    feeding_schedule_4 = FeedingSchedule(AnimalId=4, FeedId=4, Time=datetime(2023, 11, 13, 11, 45))
    veterinarian_1 = Veterinarian(Name="Dr. White", Specialty="Exotic Animals")
    veterinarian_2 = Veterinarian(Name="Dr. Green", Specialty="Mammals")
    veterinarian_3 = Veterinarian(Name="Dr. Blue", Specialty="Birds")
    veterinarian_4 = Veterinarian(Name="Dr. Black", Specialty="Reptiles")
    visit_1 = Visit(Date=date(2023, 11, 10), AnimalId=1, VeterinarianId=1)
    visit_2 = Visit(Date=date(2023, 11, 11), AnimalId=2, VeterinarianId=2)
    visit_3 = Visit(Date=date(2023, 11, 12), AnimalId=3, VeterinarianId=3)
    visit_4 = Visit(Date=date(2023, 11, 13), AnimalId=4, VeterinarianId=4)
    ticket_1 = Ticket(VisitorName="Visitor One", PurchaseDate=date(2023, 11, 1), ValidityStartDate=date(2023, 11, 5), ValidityEndDate=date(2023, 11, 15))
    ticket_2 = Ticket(VisitorName="Visitor Two", PurchaseDate=date(2023, 11, 2), ValidityStartDate=date(2023, 11, 6), ValidityEndDate=date(2023, 11, 15))
    ticket_3 = Ticket(VisitorName="Visitor Three", PurchaseDate=date(2023, 11, 3), ValidityStartDate=date(2023, 11, 7), ValidityEndDate=date(2023, 11, 15))
    ticket_4 = Ticket(VisitorName="Visitor Four", PurchaseDate=date(2023, 11, 4), ValidityStartDate=date(2023, 11, 8), ValidityEndDate=date(2023, 11, 15))
    visitor_1 = Visitor(Name="Alice", Age=34, TicketId=1)
    visitor_2 = Visitor(Name="Bob", Age=45, TicketId=2)
    visitor_3 = Visitor(Name="Charlie", Age=29, TicketId=3)
    visitor_4 = Visitor(Name="David", Age=21, TicketId=4)
    exhibit_1 = Exhibit(Name="African Safari", Theme="Savannah Animals", OpenDate=date(2023, 5, 1), HabitatId=1)
    exhibit_2 = Exhibit(Name="Rainforest Adventure", Theme="Jungle Animals", OpenDate=date(2023, 6, 12), HabitatId=2)
    exhibit_3 = Exhibit(Name="Polar Plunge", Theme="Artic Animals", OpenDate=date(2023, 7, 20), HabitatId=3)
    exhibit_4 = Exhibit(Name="Wetland Wonders", Theme="Wetlands Animals", OpenDate=date(2023, 8, 15), HabitatId=4)
    sponsorship_1 = Sponsorship(CompanyName="XYZ Corp", Amount=Decimal('5000.00'), AnimalId=1)
    sponsorship_2 = Sponsorship(CompanyName="ABC Inc", Amount=Decimal('3000.00'), AnimalId=2)
    sponsorship_3 = Sponsorship(CompanyName="DEF Ltd", Amount=Decimal('4500.00'), AnimalId=3)
    sponsorship_4 = Sponsorship(CompanyName="GHI LLC", Amount=Decimal('6000.00'), AnimalId=4)
    employee_1 = Employee(Name="William Anderson", Department="Maintenance", JoinDate=date(2015, 3, 14))
    employee_2 = Employee(Name="Patricia Robinson", Department="Security", JoinDate=date(2017, 6, 21))
    employee_3 = Employee(Name="Dorothy Martinez", Department="Concessions", JoinDate=date(2018, 10, 8))
    employee_4 = Employee(Name="Peter Carter", Department="Administration", JoinDate=date(2020, 4, 25))
    
    
    
    session.add_all([animal_1, animal_2, animal_3, animal_4, zookeeper_1, zookeeper_2, zookeeper_3, zookeeper_4, habitat_1, habitat_2, habitat_3, habitat_4, feed_1, feed_2, feed_3, feed_4, feeding_schedule_1, feeding_schedule_2, feeding_schedule_3, feeding_schedule_4, veterinarian_1, veterinarian_2, veterinarian_3, veterinarian_4, visit_1, visit_2, visit_3, visit_4, ticket_1, ticket_2, ticket_3, ticket_4, visitor_1, visitor_2, visitor_3, visitor_4, exhibit_1, exhibit_2, exhibit_3, exhibit_4, sponsorship_1, sponsorship_2, sponsorship_3, sponsorship_4, employee_1, employee_2, employee_3, employee_4])
    session.commit()
    # end of test data
    
    
except Exception as exc:
    print(f'Test Data Error: {exc}')
