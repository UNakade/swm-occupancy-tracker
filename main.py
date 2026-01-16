import os
import datetime
import requests
from dotenv import load_dotenv
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from models import Pool, PoolOccupancy

EXTERNAL_IDs = [30195, 30190, 129, 30208, 30197, 30184, 30182, 30187, 30199]
URL_BASE = "https://counter.ticos-systems.cloud/api/gates/counter?organizationUnitIds="
URL = URL_BASE + ','.join(map(str, EXTERNAL_IDs))
RESPONSE_DATETIME_FORMAT = '%a, %d %b %Y %H:%M:%S %Z'


def get_engine():
    load_dotenv()
    return create_engine(os.getenv("DB_URL"))


def get_time_from_response(response):
    response_dt = datetime.datetime.strptime(response.headers["Date"], RESPONSE_DATETIME_FORMAT)
    return response_dt.replace(second=0, microsecond=0)


def get_current_occupancies(url=URL):
    return requests.get(url)


def get_pool_from_external_id(external_id, session):
    return session.query(Pool).filter_by(external_id=external_id).one_or_none()


def write_occupancy(time_dt, occupancy, session):
    pool = get_pool_from_external_id(occupancy["organizationUnitId"], session)
    occupancy_db = PoolOccupancy(time=time_dt, occupant_count=occupancy['personCount'])
    pool.occupancy.append(occupancy_db)
    return occupancy_db


def write_current_occupancies(session, url=URL):
    response = get_current_occupancies(url)
    time_dt = get_time_from_response(response)
    occupancies = []
    for occupancy in response.json():
        occupancies.append(write_occupancy(time_dt, occupancy, session))
    return occupancies


def main():
    engine = get_engine()
    with Session(engine) as session:
        _ = write_current_occupancies(session)
        session.commit()


if __name__ == "__main__":
    main()
