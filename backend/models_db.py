from sqlalchemy import create_engine, Column, Integer, String, DECIMAL, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("mysql+pymysql://deeps:deeps123@localhost/deeps_cafe")
SessionLocal = sessionmaker(bind =engine)
Base = declarative_base()

class MenuItemDB(Base):
    __tablename__ = "menu_items"
    item_id      = Column(Integer, primary_key=True)
    name         = Column(String(50), nullable= False)
    price        = Column(DECIMAL(8, 2), nullable= False)
    stock        = Column(Integer, nullable= False)
    category     = Column(String(30))
    description  = Column(String(100))
    is_available = Column(Boolean)

class OrderDB(Base):
    __tablename__ = "orders"

    order_id = Column(Integer, primary_key=True)
    ordered_at = Column(DateTime)

class OrderItemDB(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True)

    order_id = Column(
        Integer,
        ForeignKey("orders.order_id")
    )

    item_id = Column(
        Integer,
        ForeignKey("menu_items.item_id")
    )

    quantity = Column(Integer, nullable= False)