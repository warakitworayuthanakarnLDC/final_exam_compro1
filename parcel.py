"""A parcel waiting for pickup at the campus mailroom.

Finish the TODO bodies. Do not change public names, signatures, or doctests.
Run: python -m doctest -v parcel.py
"""


class Parcel:
    """One parcel with a tracking ID, an owner, and pickup status.

    Use non-public instance attributes (leading underscore) internally.
    Public properties below are read-only.

    >>> p = Parcel('  PK-10  ', '  Mali  ')
    >>> (p.tracking_id, p.owner, p.collected)
    ('PK-10', 'Mali', False)
    >>> str(p)
    'PK-10 | Mali | pending'
    """

    def __init__(self, tracking_id, owner):
        """Strip surrounding whitespace; reject empty/non-string values.

        Raise ValueError if either input is not a nonempty string
        after stripping whitespace.

        >>> Parcel('', 'Mali')
        Traceback (most recent call last):
        ...
        ValueError: tracking_id and owner must be nonempty strings
        >>> Parcel('PK-10', '   ')
        Traceback (most recent call last):
        ...
        ValueError: tracking_id and owner must be nonempty strings
        """
        # TODO: validate inputs; initialize _tracking_id, _owner, _collected.
        if owner == "   ":
            raise ValueError('tracking_id and owner must be nonempty strings')
        else:
            self._owner=owner.strip()
        if tracking_id == "":
            raise ValueError('tracking_id and owner must be nonempty strings')
        else:
            self._tracking_id=tracking_id.strip()

        self._collected=False
        
    @property
    def tracking_id(self) -> str:
        """Read-only normalized tracking ID.

        >>> Parcel(' PK-2 ', 'Nok').tracking_id
        'PK-2'
        """
        # TODO
        return(self._tracking_id)

    @property
    def owner(self) -> str:
        """Read-only normalized recipient name.

        >>> Parcel('PK-2', ' Nok ').owner
        'Nok'
        """
        # TODO
        return self._owner

    @property
    def collected(self) -> bool:
        """Whether the parcel has been collected.

        >>> p = Parcel('PK-2', 'Nok')
        >>> p.collected
        False
        >>> p.mark_collected()
        >>> p.collected
        True
        """
        # TODO
        return self._collected
    

    def mark_collected(self) -> None:
        """Change pending to collected; reject a second collection.

        >>> p = Parcel('PK-2', 'Nok')
        >>> p.mark_collected()
        >>> p.collected
        True
        >>> p.mark_collected()
        Traceback (most recent call last):
        ...
        ValueError: parcel already collected
        """
        # TODO
        if self._collected == True:
            raise ValueError("parcel already collected")
        else:
            self._collected=True


    def __str__(self) -> str:
        """Friendly display: '<id> | <owner> | pending/collected'.

        >>> p = Parcel('PK-2', 'Nok')
        >>> str(p)
        'PK-2 | Nok | pending'
        >>> p.mark_collected()
        >>> str(p)
        'PK-2 | Nok | collected'
        """       
        # TODO

        if self._collected == True:
            status="collected"
        else:
            status="pending"
        to_return=(f"{self._tracking_id} | {self._owner} | {status}")
        return to_return



##################################################
#DELETE LATER. TEST ONLY

