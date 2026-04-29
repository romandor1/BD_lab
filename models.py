import enum
from sqlalchemy import Column, Integer, String, Float, Date, Time, Enum
from sqlalchemy.orm import declarative_base
from sqlalchemy import Boolean, ForeignKey
from sqlalchemy.orm import relationship
Base = declarative_base()

class WindDirection(enum.Enum):
    N = "N"; S = "S"; E = "E"; W = "W"; NW = "NW"; NE = "NE"; SW = "SW"; SE = "SE"; NNE = "NNE"; ENE = "ENE"; ESE = "ESE"; SSE = "SSE"; SSW = "SSW"; WSW = "WSW"; WNW = "WNW"; NNW = "NNW"

class WeatherData(Base):
    __tablename__ = 'weather_data'
    
    id = Column(Integer, primary_key=True)
    country = Column(String(100))              
    wind_degree = Column(Integer)            
    wind_kph = Column(Float)                
    wind_direction = Column(Enum(WindDirection))
    last_updated = Column(Date)                
    sunrise = Column(Time)                   
    precip_info = relationship("PrecipInfo", back_populates="weather")
class PrecipInfo(Base):
    __tablename__ = 'precip_info'
    id = Column(Integer, primary_key=True)
    weather_id = Column(Integer, ForeignKey('weather_data.id'))
    
    precip_mm = Column(Float)
    humidity = Column(Integer)
    visibility = Column(Float)
    cloud = Column(Integer)
    should_go_outside = Column(Boolean, default=None) # 
    
    weather = relationship("WeatherData", back_populates="precip_info")