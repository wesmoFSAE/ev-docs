import sys
import cantools


def check_dbc(filename):
    print(f"Checking: {filename}")

    try:
        db = cantools.database.load_file(filename)

    except Exception as e:
        print("\nFAILED: DBC could not be loaded")
        print(e)
        return False

    print("\nPASSED: DBC loaded successfully")
    print(f"Messages: {len(db.messages)}")
    print(f"Nodes: {len(db.nodes)}")

    errors = []

    # Check messages
    ids = {}

    for msg in db.messages:
        # Duplicate CAN IDs
        if msg.frame_id in ids:
            errors.append(
                f"Duplicate CAN ID {hex(msg.frame_id)}: "
                f"{ids[msg.frame_id]} and {msg.name}"
            )
        else:
            ids[msg.frame_id] = msg.name

        # Check signals
        used_bits = []

        for sig in msg.signals:
            bits = range(sig.start, sig.start + sig.length)

            for bit in bits:
                if bit in used_bits:
                    errors.append(
                        f"{msg.name}: signal {sig.name} overlaps another signal"
                    )
                used_bits.append(bit)

            if not sig.unit:
                errors.append(
                    f"{msg.name}.{sig.name}: no unit defined"
                )

    if errors:
        print("\nWARNINGS / ERRORS:")
        for error in errors:
            print(" - " + error)

        return False

    print("\nNo issues found")
    return True


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python dbc_check.py vehicle.dbc")
        sys.exit(1)

    success = check_dbc(sys.argv[1])

    sys.exit(0 if success else 1)