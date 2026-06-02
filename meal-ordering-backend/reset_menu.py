# -*- coding: utf-8 -*-
"""Reset menu and add Chinese dishes"""
import sys
sys.path.insert(0, '.')

from app.database import SessionLocal, engine, Base
from app.models.menu import Menu

def reset_menu():
    """Clear all menus and re-add Chinese dishes"""
    db = SessionLocal()
    try:
        # Clear all existing menus
        db.query(Menu).delete()
        db.commit()
        print("[OK] Cleared all existing menus")

        # Re-run the add script
        from add_guizhou_dishes import add_guizhou_dishes
        add_guizhou_dishes()

    except Exception as e:
        print(f"[ERROR] {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    reset_menu()
