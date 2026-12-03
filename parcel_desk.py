"""STUDENT-DESIGNED CLASS: Campus Parcel Pickup Desk.

Design and implement the class ParcelDesk completely on your own.
No class, attribute or method skeleton is supplied in this file.

Required public interface (see exam handout and test_system.py):

    ParcelDesk()
    register(tracking_id: str, owner: str) -> Parcel
    find(tracking_id: str) -> Parcel
    pending_for(owner: str) -> list[str]
    pickup(tracking_id: str, owner: str) -> str
    history() -> list[str]
    __len__() -> int

Receipts are strings such as "Receipt #1: PK-10 (Mali)".
No PickupRecord class exists in this revised two-class exam.

You may import Parcel from parcel.py and choose your own private data
structures, validation, and helper methods.  Do not edit test_system.py.
"""

# Write the entire ParcelDesk class below.

class ParcelDesk:
    def __init__(self,):
        self.db=[]
        self.
        pass

    def __str__(self):
        return
    def __len__(self):
        return

    def register(self,id,owner):
        self.db.append({"ID":id,"Owner":owner})
        pass
    def find(self,id):
        for i in 
        pass
    def pending_for(self,owner):
        pass
    def pickup(self,id,owner):
        pass
    def history(self):
        pass
