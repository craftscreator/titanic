from collections import Counter
from load_data import load_data


def help_command():
  """Show the list with all commands"""
  print("Available commands: ")
  print("help")
  print("show_countries")
  print("top_countries <num_countries>")
  print("quit")


def show_countries_command(countries_without_duplicates):
  """Print the list of countries without duplicates"""
  print("Countries: ")
  for country in sorted(countries_without_duplicates):
    print(country)
 


def top_countries(data, num_countries):
  """Print the top countries with the most ships"""
  list_of_all_countries = [item["COUNTRY"] for item in data]
  ships_pro_country_counter = Counter(list_of_all_countries)
  print(f"\nTop {num_countries} countries with the most ships:")
  for country, count in ships_pro_country_counter.most_common(num_countries):
    print(f"{country}: {count} ships")


def main():
  """Runs some mini tasks and the interactive Ships CLI and handles user commands."""
  all_data = load_data()
  list_of_all_countries = []
  unique_countries = set()
  for item in all_data["data"]:
    list_of_all_countries.append(item["COUNTRY"])
    unique_countries.add(item["COUNTRY"])
  countries_without_duplicates = list(unique_countries)


  print("Welcome to the Ships CLI! Enter 'help' to view available commands.")
  while True:
    command = input().strip()
    if command == "help":
      help_command()
    elif command == "show_countries":
      show_countries_command(countries_without_duplicates)
    elif command.startswith("top_countries"):
      parts = command.split()
      if len(parts) == 2 and parts[1].isdigit():
        top_countries(all_data["data"], int(parts[1]))
    
    else:
      break

if __name__ == "__main__":
  main()
