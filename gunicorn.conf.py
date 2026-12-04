"""Startet die Bambuddy-Synchronisierung im einzigen Web-Worker."""
from threading import Thread


def post_worker_init(worker):
    from app import db, run_bambuddy_sync

    with db():
        pass
    Thread(target=run_bambuddy_sync, name="bambuddy-sync", daemon=True).start()
