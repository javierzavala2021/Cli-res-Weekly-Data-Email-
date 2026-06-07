import pandas as pd
import requests
import time
from datetime import datetime, timedelta
from src.adapters.base import DatabaseAdapter


class LiveEPlantAdapter(DatabaseAdapter):
    """Transforms live Cli-Res telemetry, handles anomalies, and manages state."""

    def __init__(self, memory_dict, targets, headers):
        self.memory = memory_dict
        self.targets = targets
        self.headers = headers

    def fetch_data(self, custom_start=None, custom_end=None):
        """Pulls the live 7-day telemetry from the AWS ePlant server."""
        print(f"📥 Fetching 7-day live telemetry for {self.targets}...")

        if custom_start and custom_end:
            start_str = custom_start.strftime("%Y-%m-%d %H:%M")
            end_str = custom_end.strftime("%Y-%m-%d %H:%M")
            print(f"🕰️ TIME MACHINE ENGAGED: Fetching historical data from {start_str} to {end_str}")

        else:
            # Default Live Weekly Math (Monday to Sunday)
            today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
            last_monday = today - timedelta(days=today.weekday() + 7)
            last_sunday = last_monday + timedelta(days=6, hours=23, minutes=59, seconds=59)

            start_str = last_monday.strftime("%Y-%m-%d %H:%M")
            end_str = last_sunday.strftime("%Y-%m-%d %H:%M")
            print(f"📥 Fetching LIVE WEEKLY telemetry: {start_str} to {end_str}")

        all_tree_data = []

        for name in self.targets:

            time.sleep(3)

            payload = {
                "plantNames": [name],
                "timeStart": start_str,
                "timeStop": end_str
            }

            try:
                r = requests.post("https://api.eplant.bio/api/external/plantdata", headers=self.headers, json=payload, timeout=30)

                print(f"Server HTTP Status: {r.status_code}")

                if r.status_code == 200:
                    data = r.json()
                    if name in data:
                        df = pd.DataFrame(data[name])
                        if not df.empty:
                            df['Entity_Name'] = name
                            df.rename(columns={
                                'dendrometer': 'Dendrometer (microns)',
                                'temperature': 'Temperature_C',
                                'sample_time': 'Sample Time (UTC)'
                            }, inplace=True)
                            df['Sample Time (UTC)'] = pd.to_datetime(df['Sample Time (UTC)'], errors='coerce')
                            df['Dendrometer (microns)'] = pd.to_numeric(df['Dendrometer (microns)'], errors='coerce')
                            df['Temperature_C'] = pd.to_numeric(df['Temperature_C'], errors='coerce')
                            all_tree_data.append(df)
                            print(f"✅ Successfully downloaded {len(df)} readings for {name}.")
                        else:
                            print(f"⚠️ API returned an empty list for {name}.")
                    else:
                        print(f"⚠️ Name mismatch! '{name}' wasn't in the server response.")
                        print(f"💡 The server returned these names instead: {list(data.keys())}")
                else:
                    print(f"❌ API Rejected Request: {r.text}")

            except Exception as e:
                print(f"❌ API Connection Error for {name}: {e}")

        if not all_tree_data:
            return pd.DataFrame()

        return pd.concat(all_tree_data)
