def parse_reading(reading):
  sensor = reading ["sensor"]
  value = float(reading["value"])
  if value > -50 and value < 100:
    return (sensor, value)
  if value < -50 or value > 100:
    raise ValueError(f"{sensor} reported an unsupported value.")
  
readings = [
    {"sensor": "greenhouse", "value": "23.5"},
    {"sensor": "freezer", "value": "not available"},
    {"value": "18.0"},
    {"sensor": "boiler", "value": "140"},
]
valid_readings = []

for reading in readings:
  try:
    parsed_data = parse_reading(reading)
    valid_readings.append(parsed_data)
  except (ValueError, KeyError, TypeError) as error:
    print(error)

items = [("a", 10), ("b", 20)]

if valid_readings:
    avg = sum(readings for _, readings in valid_readings) / len(valid_readings)
    print(f"Average: {avg:.1f}")
else:
    print("No items.")
