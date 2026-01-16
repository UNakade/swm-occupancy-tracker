from models import Pool, PoolOccupancy
import main
import datetime


def test_create_pool(db_session):
    new_pool = Pool(external_id=101, name="Simulation Pool", capacity=50)
    db_session.add(new_pool)
    db_session.flush()
    retrieved = db_session.query(Pool).filter_by(external_id=101).one_or_none()
    assert retrieved is not None
    assert retrieved.name == "Simulation Pool"


def test_occupancy_relationship(db_session):
    pool = Pool(external_id=202, name="Occupancy Pool", capacity=100)
    db_session.add(pool)
    occupancy = PoolOccupancy(pool=pool, occupant_count=10)
    db_session.add(occupancy)
    db_session.flush()
    assert pool.occupancy[0].occupant_count == 10


def test_write_occupancy(db_session):
    pool = Pool(external_id=202, name="Occupancy Pool", capacity=100)
    db_session.add(pool)
    db_session.flush()
    occupancy_dict = {
        "organizationUnitId": 202,
        "personCount": 50,
        "maxPersonCount": 100
    }
    _ = main.write_occupancy(datetime.datetime.now(), occupancy_dict, db_session)
    db_session.flush()
    assert pool.occupancy[0].occupant_count == 50
