"""Series put in one folder: the news about the one that goes is about the one that stays."""

from datetime import datetime

from sqlalchemy import delete, select

from app.db import SessionLocal
from app.models import Series
from app.plugins import manager
from conftest import Installed

nb = Installed()
BOOKS = (990001, 990002, 990003)


def test_its_news_is_the_others_now(client):
    at = datetime(2026, 1, 1)
    with SessionLocal() as db:
        nb.ensure_tables(db)
        gone, stays, other = db.query(Series).limit(3)
        rows = [
            {"book_id": b, "series_id": s.id, "new_series": True, "added_at": at}
            for b, s in zip(BOOKS, (gone, stays, other), strict=True)
        ]
        db.execute(nb.table.insert(), rows)
        db.commit()
        manager.series_merged(db, gone, stays)
        db.commit()
        t = nb.table.c
        q = select(t.book_id, t.series_id, t.new_series).where(t.book_id.in_(BOOKS)).order_by(t.book_id)
        left = [tuple(r) for r in db.execute(q)]
        assert left == [(BOOKS[0], stays.id, False), (BOOKS[1], stays.id, True), (BOOKS[2], other.id, True)]
        db.execute(delete(nb.table).where(t.book_id.in_(BOOKS)))
        db.commit()
