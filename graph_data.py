MUNICIPALITY_NAME = "Palo, Leyte"

# Distances are estimates in metres. Offshore Islet has no road on purpose.
GRAPH = {
    "Municipal Hall": {
        "Town Plaza": 500,
        "Central School": 1200,
    },
    "Town Plaza": {
        "Municipal Hall": 500,
        "Palo Cathedral": 600,
        "Bernard Reed Bridge": 800,
    },
    "Palo Cathedral": {
        "Town Plaza": 600,
        "Police Station": 300,
        "Public Market": 400,
    },
    "Police Station": {
        "Palo Cathedral": 300,
        "Jeepney Terminal": 500,
    },
    "Public Market": {
        "Palo Cathedral": 400,
        "Jeepney Terminal": 400,
        "Fire Station": 1000,
        "Pawing Junction": 3500,
    },
    "Jeepney Terminal": {
        "Police Station": 500,
        "Public Market": 400,
    },
    "Central School": {
        "Municipal Hall": 1200,
        "Rural Health Unit": 400,
    },
    "Rural Health Unit": {
        "Central School": 400,
        "Fire Station": 700,
    },
    "Fire Station": {
        "Public Market": 1000,
        "Rural Health Unit": 700,
        "Candahug Junction": 1500,
    },
    "Bernard Reed Bridge": {
        "Town Plaza": 800,
        "Government Center": 900,
    },
    "Government Center": {
        "Bernard Reed Bridge": 900,
        "Candahug Junction": 800,
        "MacArthur Landing Memorial": 6500,
    },
    "Candahug Junction": {
        "Fire Station": 1500,
        "Government Center": 800,
        "Red Beach": 2000,
    },
    "Red Beach": {
        "Candahug Junction": 2000,
        "MacArthur Landing Memorial": 2500,
    },
    "MacArthur Landing Memorial": {
        "Government Center": 6500,
        "Red Beach": 2500,
    },
    "Pawing Junction": {
        "Public Market": 3500,
        "UP School of Health Sciences": 2000,
        "Guinhangdan Hill": 9000,
    },
    "UP School of Health Sciences": {
        "Pawing Junction": 2000,
        "Guinhangdan Hill": 8000,
    },
    "Guinhangdan Hill": {
        "Pawing Junction": 9000,
        "UP School of Health Sciences": 8000,
    },
    "Offshore Islet": {},
}
