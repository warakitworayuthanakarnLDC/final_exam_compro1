"""Readable end-to-end tests for the Campus Parcel Pickup Desk.

Run from the exam folder:
    python test_system.py

This is ordinary Python: print(), if-statements and try/except.
No unittest or third-party testing framework is used.

Do not modify this supplied file during the examination.
"""

from parcel import Parcel
from parcel_desk import ParcelDesk

passed = 0
failed = 0


def check(label, actual, expected):
    """Print what happened, what should happen, and whether they match."""
    global passed, failed
    correct = actual == expected
    print(f"  {label}")
    print(f"    actual:   {actual!r}")
    print(f"    expected: {expected!r}")
    print(f"    {'PASS' if correct else 'FAIL'}")
    if correct:
        passed += 1
    else:
        failed += 1


def check_same(label, first, second):
    """Confirm that two references point to the SAME object."""
    check(label, first is second, True)


def expect_error(label, error_type, action):
    """Check that an operation rejects bad input with the right error type."""
    global passed, failed
    print(f"  {label}")
    try:
        action()
    except error_type as exc:
        print(f"    rejected with {type(exc).__name__}: {exc}")
        print("    PASS")
        passed += 1
    except Exception as exc:
        print(f"    unexpected error: {type(exc).__name__}: {exc}")
        print(f"    expected: {error_type.__name__}")
        print("    FAIL")
        failed += 1
    else:
        print(f"    expected {error_type.__name__}, but no error was raised")
        print("    FAIL")
        failed += 1


def run_scene(number, title, action):
    """Keep testing subsequent scenes if one implementation is incomplete."""
    global failed
    print(f"\n{'=' * 66}")
    print(f"SCENE {number}: {title}")
    print('=' * 66)
    try:
        action()
    except Exception as exc:
        print(f"  UNEXPECTED ERROR: {type(exc).__name__}: {exc}")
        print("  This scene could not finish; see the error above.")
        failed += 1


def scene_1():
    parcel = Parcel('  PK-001  ', '  Mali  ')
    print('Registered parcel:', str(parcel))
    check('Tracking ID trimmed', parcel.tracking_id, 'PK-001')
    check('Owner trimmed', parcel.owner, 'Mali')
    check('Starts uncollected', parcel.collected, False)
    check('Friendly display', str(parcel), 'PK-001 | Mali | pending')


def scene_2():
    print('Invalid parcel details must be rejected.')
    for tracking_id, owner in [('', 'Mali'), ('PK-1', ' '),
                               (123, 'Mali'), ('PK-1', None)]:
        expect_error(f'Parcel({tracking_id!r}, {owner!r})',
                     ValueError, lambda t=tracking_id, o=owner: Parcel(t, o))
    parcel = Parcel('PK-1', 'Mali')
    print('Public properties must be read-only.')
    for name, value in [('tracking_id', 'BAD'),
                        ('owner', 'BAD'), ('collected', True)]:
        expect_error(f'Cannot assign parcel.{name}', AttributeError,
                     lambda n=name, v=value: setattr(parcel, n, v))


def scene_3():
    parcel = Parcel('PK-1', 'Mali')
    print('Before pickup:', parcel)
    parcel.mark_collected()
    print('After pickup: ', parcel)
    check('Collected status changes', parcel.collected, True)
    check('Display changes', str(parcel), 'PK-1 | Mali | collected')
    expect_error('Cannot collect parcel twice', ValueError, parcel.mark_collected)


def scene_4():
    desk = ParcelDesk()
    print('A new desk contains no parcels or receipts.')
    check('Pending count', len(desk), 0)
    check('Pending IDs for Mali', desk.pending_for('Mali'), [])
    check('Pickup history', desk.history(), [])


def scene_5():
    desk = ParcelDesk()
    parcel = desk.register('  PK-10 ', ' Mali ')
    print('Registered:', parcel)
    check('Returned item is a Parcel', isinstance(parcel, Parcel), True)
    check_same('find() returns the exact stored object', parcel, desk.find('PK-10'))
    check('Pending count after registering', len(desk), 1)
    check('Mali pending IDs', desk.pending_for('Mali'), ['PK-10'])
    expect_error('Duplicate normalized ID is rejected', ValueError,
                 lambda: desk.register(' PK-10 ', 'Nok'))
    check('Failed duplicate does not add a parcel', len(desk), 1)


def scene_6():
    desk = ParcelDesk()
    expect_error('Missing find() ID', KeyError, lambda: desk.find('missing'))
    expect_error('Missing pickup() ID', KeyError,
                 lambda: desk.pickup('missing', 'Mali'))
    expect_error('Invalid parcel cannot be registered', ValueError,
                 lambda: desk.register('  ', 'Mali'))
    check('Desk remains empty', len(desk), 0)


def scene_7():
    desk = ParcelDesk()
    for tracking_id, owner in [('Z9', 'Mali'), ('X2', 'Nok'), ('A1', 'Mali')]:
        desk.register(tracking_id, owner)
    print('Registered in order: Z9 (Mali), X2 (Nok), A1 (Mali)')
    print('Pending for Mali:', desk.pending_for('Mali'))
    print('Pending for Nok: ', desk.pending_for('Nok'))
    check('Mali IDs sorted', desk.pending_for('Mali'), ['A1', 'Z9'])
    check('Nok IDs filtered', desk.pending_for('Nok'), ['X2'])
    check('No IDs for absent recipient', desk.pending_for('Dan'), [])
    check('Total pending count', len(desk), 3)


def scene_8():
    desk = ParcelDesk()
    parcel = desk.register('PK-10', 'Mali')
    print('Parcel:', parcel)
    print('Attempt pickup by Nok (not the recipient)')
    expect_error('Wrong recipient refused', ValueError,
                 lambda: desk.pickup('PK-10', 'Nok'))
    print('Parcel after refusal:', parcel)
    check('Still uncollected', parcel.collected, False)
    check('Pending count unchanged', len(desk), 1)
    check('No receipt was generated', desk.history(), [])


def scene_9():
    desk = ParcelDesk()
    mali = desk.register('PK-10', 'Mali')
    nok = desk.register('PK-20', 'Nok')
    print('Before pickup:', mali, '|', nok)
    receipt_1 = desk.pickup('PK-20', 'Nok')
    receipt_2 = desk.pickup('PK-10', 'Mali')
    print('First pickup receipt: ', receipt_1)
    print('Second pickup receipt:', receipt_2)
    print('After pickup: ', mali, '|', nok)
    print('History:', desk.history())
    check('Pickup returns a string', isinstance(receipt_1, str), True)
    check('First receipt number and owner', receipt_1, 'Receipt #1: PK-20 (Nok)')
    check('Second receipt number and owner', receipt_2, 'Receipt #2: PK-10 (Mali)')
    check('Both objects were collected', (mali.collected, nok.collected), (True, True))
    check('No pending parcels remain', len(desk), 0)
    check('Mali pending list now empty', desk.pending_for('Mali'), [])
    check('Pickup history stays in chronological order',
          desk.history(), [receipt_1, receipt_2])
    expect_error('Repeat pickup is refused', ValueError,
                 lambda: desk.pickup('PK-10', 'Mali'))
    check('Repeat pickup makes no extra receipt', len(desk.history()), 2)
    outside = desk.history()
    outside.clear()  # Attempt to change history through the returned list
    print('An external caller cleared its copy of the history list.')
    print('Desk history remains:', desk.history())
    check('history() returns a defensive copy', desk.history(),
          [receipt_1, receipt_2])


run_scene(1, 'Parcel creation and display', scene_1)
run_scene(2, 'Invalid parcel data and read-only properties', scene_2)
run_scene(3, 'Collecting a parcel once', scene_3)
run_scene(4, 'Empty parcel desk', scene_4)
run_scene(5, 'Registering, finding, and rejecting duplicates', scene_5)
run_scene(6, 'Unknown parcels and invalid registration', scene_6)
run_scene(7, 'Sorting and filtering pending parcels', scene_7)
run_scene(8, 'Wrong-recipient pickup leaves state unchanged', scene_8)
run_scene(9, 'Real pickups, receipts, and safe history', scene_9)

print('\n' + '=' * 66)
print(f'FINAL RESULT: {passed} passed, {failed} failed')
print('ALL CHECKS PASSED' if failed == 0 else 'SOME CHECKS FAILED — see details above')
print('=' * 66)

if failed:
    raise SystemExit(1)
