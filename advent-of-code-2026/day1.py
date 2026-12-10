from pathlib import Path

def read_input(input_file):
  outlist = []
  with open(input_file, "r") as file:
    for line_number, line in enumerate(file, start=1):
      line = line.strip()
      
      if not line:
        continue
      
      outlist.append(line)
      
  return outlist

def main():
    input_path = Path(__file__).with_name("day1_input.txt")
    raw_data = read_input(input_path)

    counts = {}
    for value in raw_data:
        counts[value] = counts.get(value, 0) + 1

    most_frequent = sorted(counts.items(), key=lambda item: item[1], reverse=True)[:3]
    least_frequent = sorted(counts.items(), key=lambda item: item[1], reverse=False)[:3]

    mfv_product = 1
    for value, _ in most_frequent:
        mfv_product *= int(value)

    lfv_product = 1
    for value, _ in least_frequent:
        lfv_product *= int(value)

    print(f"Most frequent values: {most_frequent}")
    print(f"Least frequent values: {least_frequent}")
    print(f"MFV product: {mfv_product}")
    print(f"LFV product: {lfv_product}")

if __name__ == "__main__":
    main()
