from record_adt import SensorNodeADT


def main() -> None:
    sensor = SensorNodeADT(
        student_name="Paris Ethan Axel M. Porteza",
        student_id="20241000027",
        capacity=7,
    )
    sensor.initialize()

    # Personalized sequence: N=7 readings starting at Y=9, stepping by 4
    personalized_readings = [9, 13, 17, 21, 25, 29, 33]

    print("Inserting personalized sensor readings...")
    for reading in personalized_readings:
        sensor.insert_record(reading)

    # Attempt N + 1 insertion to verify overflow finiteness
    print("\nAttempting N + 1 insertion (37) to test overflow handling...")
    sensor.insert_record(37)

    print()
    sensor.display_all()
    metrics = sensor.compute_refined_metric()
    print(f"Refined Metrics : {metrics}")


if __name__ == "__main__":
    main()