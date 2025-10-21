# Databricks notebook source
#!/usr/bin/env python3
"""
Crime Data Generator
Generates realistic sample crime data for testing the Crime Analysis System
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import json

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Configuration
NUM_RECORDS = 5000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)

# Crime types with realistic weights
CRIME_TYPES = [
    ('Theft', 0.25),
    ('Burglary', 0.15),
    ('Assault', 0.12),
    ('Vandalism', 0.10),
    ('Drug Offense', 0.08),
    ('Fraud', 0.08),
    ('Robbery', 0.06),
    ('Vehicle Theft', 0.05),
    ('Domestic Violence', 0.05),
    ('Public Disorder', 0.04),
    ('Trespassing', 0.02)
]

# Locations with weights
LOCATIONS = [
    ('Downtown', 0.20),
    ('Residential Area', 0.18),
    ('Commercial District', 0.15),
    ('Park', 0.10),
    ('School Zone', 0.08),
    ('Industrial Area', 0.07),
    ('Suburban', 0.12),
    ('Financial District', 0.05),
    ('Entertainment Quarter', 0.03),
    ('Transit Hub', 0.02)
]

# Time patterns (hour weights)
HOUR_WEIGHTS = {
    0: 0.02, 1: 0.01, 2: 0.01, 3: 0.01, 4: 0.01, 5: 0.02,
    6: 0.03, 7: 0.04, 8: 0.05, 9: 0.06, 10: 0.07, 11: 0.08,
    12: 0.09, 13: 0.08, 14: 0.07, 15: 0.08, 16: 0.09, 17: 0.08,
    18: 0.07, 19: 0.06, 20: 0.05, 21: 0.04, 22: 0.03, 23: 0.02
}

def weighted_choice(choices):
    """Select item based on weights"""
    items, weights = zip(*choices)
    return np.random.choice(items, p=weights)

def generate_random_date():
    """Generate random date between start and end"""
    delta = END_DATE - START_DATE
    random_days = random.randint(0, delta.days)
    random_date = START_DATE + timedelta(days=random_days)
    
    # Add weighted hour selection
    hour = np.random.choice(list(HOUR_WEIGHTS.keys()), p=list(HOUR_WEIGHTS.values()))
    minute = random.randint(0, 59)
    
    return random_date.replace(hour=hour, minute=minute)

def generate_severity(crime_type):
    """Generate severity based on crime type"""
    severity_map = {
        'Theft': (2, 6),
        'Burglary': (4, 8),
        'Assault': (6, 10),
        'Vandalism': (1, 4),
        'Drug Offense': (3, 7),
        'Fraud': (2, 6),
        'Robbery': (7, 10),
        'Vehicle Theft': (4, 7),
        'Domestic Violence': (6, 9),
        'Public Disorder': (2, 5),
        'Trespassing': (1, 3)
    }
    
    min_sev, max_sev = severity_map.get(crime_type, (1, 10))
    return random.randint(min_sev, max_sev)

def generate_description(crime_type, location):
    """Generate realistic crime descriptions"""
    descriptions = {
        'Theft': [
            f"Reported theft of personal belongings at {location}",
            f"Shoplifting incident reported at {location}",
            f"Bicycle theft reported in {location}",
            f"Purse snatching incident at {location}"
        ],
        'Burglary': [
            f"Break-in reported at residential property in {location}",
            f"Commercial burglary at business in {location}",
            f"Home invasion incident in {location}",
            f"Unlawful entry reported in {location}"
        ],
        'Assault': [
            f"Physical altercation reported at {location}",
            f"Assault incident requiring medical attention in {location}",
            f"Domestic dispute escalation at {location}",
            f"Bar fight incident reported in {location}"
        ],
        'Vandalism': [
            f"Property damage reported at {location}",
            f"Graffiti vandalism in {location}",
            f"Vehicle vandalism reported in {location}",
            f"Public property damage at {location}"
        ]
    }
    
    default_desc = f"{crime_type} incident reported at {location}"
    crime_descriptions = descriptions.get(crime_type, [default_desc])
    return random.choice(crime_descriptions)

def generate_coordinates(location):
    """Generate approximate coordinates for locations"""
    # Base coordinates (example city center)
    base_coords = {
        'Downtown': (40.7589, -73.9851),
        'Residential Area': (40.7505, -73.9934),
        'Commercial District': (40.7614, -73.9776),
        'Park': (40.7829, -73.9654),
        'School Zone': (40.7549, -73.9840),
        'Industrial Area': (40.7282, -74.0776),
        'Suburban': (40.8176, -73.8782),
        'Financial District': (40.7074, -74.0113),
        'Entertainment Quarter': (40.7580, -73.9855),
        'Transit Hub': (40.7527, -73.9772)
    }
    
    base_lat, base_lon = base_coords.get(location, (40.7589, -73.9851))
    
    # Add small random offset
    lat_offset = random.uniform(-0.01, 0.01)
    lon_offset = random.uniform(-0.01, 0.01)
    
    return round(base_lat + lat_offset, 6), round(base_lon + lon_offset, 6)

def generate_crime_data():
    """Generate the main crime dataset"""
    print(f"Generating {NUM_RECORDS} crime records...")
    
    records = []
    for i in range(NUM_RECORDS):
        crime_type = weighted_choice(CRIME_TYPES)
        location = weighted_choice(LOCATIONS)
        date = generate_random_date()
        severity = generate_severity(crime_type)
        description = generate_description(crime_type, location)
        latitude, longitude = generate_coordinates(location)
        
        record = {
            'crime_id': f"CR{str(i+1).zfill(6)}",
            'date': date.strftime('%Y-%m-%d %H:%M:%S'),
            'crime_type': crime_type,
            'location': location,
            'severity': severity,
            'description': description,
            'latitude': latitude,
            'longitude': longitude,
            'status': random.choice(['Open', 'Closed', 'Under Investigation']),
            'officer_id': f"OFF{random.randint(100, 999)}",
            'district': random.choice(['District 1', 'District 2', 'District 3', 'District 4'])
        }
        
        records.append(record)
        
        if (i + 1) % 1000 == 0:
            print(f"Generated {i + 1} records...")
    
    return records

def create_multiple_datasets():
    """Create multiple datasets for different scenarios"""
    
    # Main dataset
    main_data = generate_crime_data()
    df_main = pd.DataFrame(main_data)
    df_main.to_csv('crime_data_main.csv', index=False)
    print(f"Created crime_data_main.csv with {len(main_data)} records")
    
    # Historical data (different time period)
    print("\nGenerating historical data...")
    global START_DATE, END_DATE
    START_DATE = datetime(2020, 1, 1)
    END_DATE = datetime(2022, 12, 31)
    
    historical_data = generate_crime_data()
    df_historical = pd.DataFrame(historical_data)
    df_historical.to_csv('crime_data_historical.csv', index=False)
    print(f"Created crime_data_historical.csv with {len(historical_data)} records")
    
    # High-crime area focus
    print("\nGenerating high-crime area dataset...")
    high_crime_locations = [
        ('Downtown', 0.40),
        ('Commercial District', 0.30),
        ('Entertainment Quarter', 0.20),
        ('Transit Hub', 0.10)
    ]
    
    global LOCATIONS
    original_locations = LOCATIONS
    LOCATIONS = high_crime_locations
    
    high_crime_data = generate_crime_data()
    df_high_crime = pd.DataFrame(high_crime_data)
    df_high_crime.to_csv('crime_data_high_crime_areas.csv', index=False)
    print(f"Created crime_data_high_crime_areas.csv with {len(high_crime_data)} records")
    
    # Restore original locations
    LOCATIONS = original_locations

def create_sample_small():
    """Create a small sample for quick testing"""
    print("\nGenerating small sample dataset...")
    global NUM_RECORDS
    NUM_RECORDS = 100
    
    sample_data = generate_crime_data()
    df_sample = pd.DataFrame(sample_data)
    df_sample.to_csv('crime_data_sample.csv', index=False)
    print(f"Created crime_data_sample.csv with {len(sample_data)} records")

def generate_metadata():
    """Generate metadata file"""
    metadata = {
        "dataset_info": {
            "name": "Synthetic Crime Data",
            "version": "1.0",
            "generated_date": datetime.now().isoformat(),
            "total_records": NUM_RECORDS,
            "date_range": {
                "start": START_DATE.isoformat(),
                "end": END_DATE.isoformat()
            }
        },
        "schema": {
            "crime_id": "Unique identifier for each crime",
            "date": "Date and time of crime occurrence",
            "crime_type": "Type/category of crime",
            "location": "Location where crime occurred",
            "severity": "Severity score (1-10)",
            "description": "Brief description of the incident",
            "latitude": "Geographic latitude",
            "longitude": "Geographic longitude",
            "status": "Investigation status",
            "officer_id": "Assigned officer ID",
            "district": "Police district"
        },
        "statistics": {
            "crime_types": dict(CRIME_TYPES),
            "locations": dict(LOCATIONS),
            "severity_range": "1-10"
        }
    }
    
    with open('dataset_metadata.json', 'w') as f:
        json.dump(metadata, f, indent=2)
    
    print("Created dataset_metadata.json")

def main():
    """Main function to generate all datasets"""
    print("Crime Data Generator")
    print("==================")
    
    # Create output directory if it doesn't exist
    import os
    if not os.path.exists('sample_data'):
        os.makedirs('sample_data')
        print("Created sample_data directory")
    
    # Change to sample_data directory
    os.chdir('sample_data')
    
    # Generate all datasets
    create_multiple_datasets()
    create_sample_small()
    generate_metadata()
    
    print("\n" + "="*50)
    print("Data generation completed!")
    print("Files created:")
    print("- crime_data_main.csv (Main dataset)")
    print("- crime_data_historical.csv (Historical data)")
    print("- crime_data_high_crime_areas.csv (High-crime focus)")
    print("- crime_data_sample.csv (Small sample)")
    print("- dataset_metadata.json (Metadata)")
    print("\nUpload any of these CSV files to the Crime Analysis System")

if __name__ == "__main__":
    main()