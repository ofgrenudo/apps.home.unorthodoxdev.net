from common.db import DSN
import sqlalchemy


def get_engine():
    engine = sqlalchemy.create_engine(DSN)
    return engine
