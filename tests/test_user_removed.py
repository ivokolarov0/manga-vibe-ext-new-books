"""Removing an account takes its "seen until" along, and nobody else's."""

from datetime import datetime

from sqlalchemy import delete, func, select

from app import users
from app.db import SessionLocal
from conftest import Installed

nb = Installed()
GONE, KEPT = 4711, 4712


def test_a_removed_accounts_seen_goes(client):
    with SessionLocal() as db:
        nb.ensure_tables(db)
        for uid in (GONE, KEPT):
            db.execute(nb.seen.insert().values(user_id=uid, seen_at=datetime(2026, 1, 1)))
        db.commit()
        users.forget(db, GONE)
        db.commit()
        user = nb.seen.c.user_id
        left = dict(db.execute(select(user, func.count()).where(user.in_([GONE, KEPT])).group_by(user)).tuples().all())
        assert left == {KEPT: 1}
        db.execute(delete(nb.seen).where(user == KEPT))
        db.commit()
