from sqlalchemy import create_engine

engine = create_engine("mysql+pymysql://saad:Saad%401234@localhost:3306/blog_db", echo=True)