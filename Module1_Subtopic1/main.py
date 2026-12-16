from record_adt import SensorNodeADT

node = SensorNodeADT("Paris Ethan Axel M. Porteza", "20241000027", 7)
node.initialize()

readings = [9, 13, 17, 21, 25, 29, 33]
for r in readings:
    node.insert_record(r)

# Test overflow (N + 1)
node.insert_record(37)

node.display_all()
print("Refined Metrics:", node.compute_refined_metric())