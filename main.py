import requests
import csv
import json
import os

output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

def fetch_data(url):
    try:
        url = url + "/standings/football/fbs"
        
        response = requests.get(url)
        response.raise_for_status()

        return response.json()
    
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None

def json_to_csv(data, filename = "fbs_standings.csv"):
    if not data:
        print("No data to write to CSV.")
        return
    
    filepath = os.path.join(output_dir, filename)
    
    try:
        if not isinstance(data, dict) or "data" not in data:
            print("Incorrect data format.")
            return 

        all_teams = []
        for conference in data["data"]:
            conference_name = conference.get("conference", "Unknown")
            standings = conference.get("standings", [])

            for team in standings:
                team['conference'] = conference_name
                all_teams.append(team)

        if len(all_teams) == 0:
            print("No team data found.")
            return

        fieldnames = all_teams[0].keys()

        with open(filepath, mode = 'w', newline = '', encoding = 'utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames = fieldnames)
            writer.writeheader()
            
            for team in all_teams:
                writer.writerow(team) 

        print(f"Data written to {filepath}")
        print(f"Total teams: {len(all_teams)}")

    except Exception as e:
        print(f"An error occurred while writing to CSV: {e}")

if __name__ == "__main__":
    url = "https://ncaa-api.henrygd.me"

    stats = fetch_data(url)

    if stats:
        json_to_csv(stats, "fbs_standings.csv")
    else:
        print("Failed to get data.")