
def count_batteries_by_health(present_capacities):
  # Every battery is compared with the same 120 Ah rated capacity.
  rated_capacity = 120
  counts = {
    "healthy": 0,
    "exchange": 0,
    "failed": 0
  }

  for present_capacity in present_capacities:
    # Calculate  state-of-health (SoH) of a battery
    state_of_health = 100 * present_capacity / rated_capacity

    # Classify SoH: >83% healthy, 63–83% exchange, and <63% failed.
    if state_of_health > 83:
      counts["healthy"] += 1
    elif state_of_health >= 63:
      counts["exchange"] += 1
    else:
      counts["failed"] += 1

  return counts


def test_bucketing_by_health():
  print("Counting batteries by SoH...\n")
  present_capacities = [113, 116, 80, 95, 92, 70]
  counts = count_batteries_by_health(present_capacities)
  assert(counts["healthy"] == 2)
  assert(counts["exchange"] == 3)
  assert(counts["failed"] == 1)

  # Test both sides of 83% and 63%, including the exact boundary values
  boundary_counts = count_batteries_by_health([100, 99.6, 76, 75.6])
  assert(boundary_counts["healthy"] == 1)
  assert(boundary_counts["exchange"] == 2)
  assert(boundary_counts["failed"] == 1)
  print("Done counting :)")


if __name__ == '__main__':
  test_bucketing_by_health()
