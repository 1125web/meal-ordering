# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, '.')

from app.database import SessionLocal
from app.models.menu import Menu

db = SessionLocal()
menus = db.query(Menu).all()

print(f"Total: {len(menus)} dishes\n")
for m in menus:
    print(f"{m.name} | {m.category} | {m.price}")
db.close()
