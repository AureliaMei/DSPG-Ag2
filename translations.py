"""Dutch -> English translations for the Amsterdam road-accident EDA (A2_duo.ipynb).

Everything that needs translating lives in this file:

* COLUMNS_EN / VALUES_EN: accident data (ongevallen_2023.csv, ongevallen_2024.csv, and the raw
  BRON export in 2023-2025/ as loaded by load_bron.py)
* SEGMENT_COLUMNS_EN / SEGMENT_VALUES_EN: 30 km/h street segments (amsterdam-30kmh-segments.csv)

Use translate(df) and translate_segments(df) to apply them. To change a label, edit it here
and restart the notebook kernel (Python caches imported modules).

Proper nouns (street names, places, districts, Rijkswaterstaat district names) are not translated.
"""


# ---------------------------------------------------------------------------
# Column names
# ---------------------------------------------------------------------------
COLUMNS_EN = {
    "FID": "fid",
    "shape": "geometry",
    "verkeersongeval_nummer": "accident_id",
    "jaar_ongeval": "year",
    "verkeersongeval_afloop": "severity",
    "aantal_partijen": "n_parties",
    "partij_1_objecttype": "party_1_type",
    "partij_1_objecttype_overig": "party_1_type_other",
    "partij_2_objecttype": "party_2_type",
    "partij_2_objecttype_overig": "party_2_type_other",
    "aard_ongeval": "collision_type",
    "niveau_koppelen": "location_match_level",
    "wegsituatie": "road_layout",
    "bebouwde_kom": "built_up_area",
    "maximum_snelheid": "speed_limit",
    "wegverlichting": "street_lighting",
    "wegverharding": "road_pavement",
    "wegdek": "road_surface",
    "lichtgesteldheid": "light_condition",
    "zichtafstand": "visibility_distance",
    "weersgesteldheid": "weather",
    "bijz_verkeersmaatregel": "special_traffic_measure",
    "bijz_verkeersmaatregel_overig": "special_traffic_measure_other",
    "bijz_infrastructuur": "special_infrastructure",
    "bijz_infrastructuur_overig": "special_infrastructure_other",
    "bijz_tijdelijke_aard": "temporary_situation",
    "bijz_tijdelijke_aard_overig": "temporary_situation_other",
    "junctie_id": "junction_id",
    "wegvak_id": "road_segment_id",
    "hectometer": "hectometer",
    "straatnaam": "street_name",
    "woonplaats": "town",
    "actueel": "is_current",
    "wegbeheerder": "road_authority",
    "gemeente": "municipality",
    "provincie": "province",
    "dienstnaam": "rws_service",
    "districtnaam": "rws_district",
    "indicatie_alcohol": "alcohol_indicated",
}

# ---------------------------------------------------------------------------
# Category values (keys are the ENGLISH column names)
# ---------------------------------------------------------------------------
YES_NO = {"Ja": "Yes", "Nee": "No"}

PARTY_TYPES = {
    "Personenauto": "Car",
    "Bestelauto": "Van",
    "Vrachtauto": "Truck",
    "Trekker": "Tractor unit",
    "Trekker met oplegger": "Semi-truck",
    "Landbouwvoertuig": "Agricultural vehicle",
    "Bus": "Bus",
    "Trein/tram": "Train/tram",
    "Motor": "Motorcycle",
    "Bromfiets": "Moped",
    "Snorfiets": "Light moped",
    "Brommobiel": "Microcar",
    "Fiets": "Bicycle",
    "e-bike": "E-bike",
    "Scootmobiel": "Mobility scooter",
    "Voetganger": "Pedestrian",
    "Dier": "Animal",
    "Boom": "Tree",
    "Lichtmast": "Lamp post",
    "Los voorwerp": "Loose object",
    "Overig vast object": "Other fixed object",
    "Overig wegmeubilair": "Other street furniture",
    "Onbekend voertuig i.g.v. doorrijder": "Unknown vehicle (hit-and-run)",
}

# Free-text party descriptions, after normalisation (all values occurring in Amsterdam)
PARTY_OTHER = {
    "PARTIJ ONTBREEKT": "Party missing",
    "GEEN PARTIJ": "No other party",
    "BEDRIJFSAUTO": "Commercial vehicle",
    "TAXI": "Taxi",
    "POLITIEAUTO": "Police car",
    "VOERTUIG": "Vehicle",
    "VOERTUIGEN": "Vehicles",
    "ONBEKEND VOERTUIG": "Unknown vehicle",
    "VOERTUIG ONBEKEND": "Unknown vehicle",
    "FATBIKE": "Fatbike",
    "FABIKE": "Fatbike",
    "SPEED PEDELEC": "Speed pedelec",
    "SPEEDPEDELEC": "Speed pedelec",
    "E-STEP": "E-scooter",
    "ELEKTRISCHE STEP": "E-scooter",
    "SEGWAY": "Segway",
    "SKATEBOARD": "Skateboard",
    "BIJZ. BROMFIETS": "Special moped",
    "DRIEWIELIG MOTORRIJTUIG": "Three-wheeled motor vehicle",
    "MMBS": "MMBS (abbreviation, meaning unclear)",
    "INVALIDENWAGEN": "Disability vehicle",
    "ROLSTOEL": "Wheelchair",
    "KINDERWAGEN": "Pram",
    "WINKELWAGEN": "Shopping trolley",
    "SPEELGOED": "Toy",
    "AANHANGER": "Trailer",
    "AANHANGWAGEN": "Trailer",
    "AANHANGER < 750": "Trailer",
    "OPLEGGER": "Semi-trailer",
    "TOURCARAVAN": "Caravan",
    "BOUWVOERTUIG": "Construction vehicle",
    "GRAAFMACHINE": "Excavator",
    "SHOVEL": "Wheel loader",
    "VORKHEFTRUCK": "Forklift",
    "VEEGMACHINE": "Street sweeper",
    "MOBIELE KRAAN": "Mobile crane",
    "BOUWKRAAN": "Construction crane",
    "MOBIELE MACHINE": "Mobile machinery",
    "LANDBOUWTREKKER": "Agricultural tractor",
    "SLOEP": "Boat",
    "WOONBOOT": "Houseboat",
    "HUISDIER": "Pet",
    "DIEREN/DIERENVERBLIJVEN": "Animals/animal enclosure",
    "VERKEERSBORD": "Traffic sign",
    "VERKEERSLICHT": "Traffic light",
    "VERKEERSZUIL": "Traffic bollard",
    "WEGWIJZER": "Signpost",
    "PLAATSNAAMBORD": "Town name sign",
    "VAARWEGMARKERI": "Waterway marker",
    "ABRI": "Bus shelter",
    "BANK": "Bench",
    "FIETSSTANDAARD": "Bicycle rack",
    "PLANTENBAK": "Planter",
    "KABELKAST": "Cable box",
    "KABEL": "Cable",
    "MEERPAAL": "Mooring post",
    "HEKWERK": "Fence",
    "HEK/POORT": "Fence/gate",
    "MUUR": "Wall",
    "GEBOUW": "Building",
    "BRUG": "Bridge",
    "DEUR": "Door",
    "RAAM": "Window",
    "KOZIJN": "Window frame",
    "GLAS": "Glass",
    "LUIFEL": "Canopy",
    "ZONWERING": "Awning",
    "PARASOL": "Parasol",
    "CONTAINER": "Container",
    "STEEN": "Stone",
    "GOED": "Goods/cargo",
    "GOLFARTIKEL": "Golf equipment",
    "BODEMVERBETERA": "Soil improver",
    "BLOEM/PLANT/BOOM/STRUIK": "Plant/tree/shrub",
    "LANDBOUW AANHANGWAGEN": "Agricultural trailer",
    "GELUIDSWAL": "Noise barrier",
    "MEUBILAIR/STOFFERING": "Furniture",
    "PLAATMATERIAAL": "Sheet material",
    "SPEELGOEDSTEP": "Toy scooter",
    "HOUT": "Wood",
    "ONROEREND GOED": "Property/real estate",
    "RIJTUIG": "Carriage",
    "SLUIS": "Lock (waterway)",
    "VLAGGEMAST": "Flagpole",
    "PRAATPAAL": "Emergency phone post",
    "TUINARTIKELEN": "Garden items",
    "ZWAAR VIERWIELIG MOTORRIJTUIG": "Heavy quadricycle",
    "LIFT": "Lift",
    "KAMPEERWAGEN": "Camper van",
    "ONBEKEND": "Unknown",
    "OVERIG": "Other",
    "OVERIGE": "Other",
    "ANDERS": "Other",
}

VALUES_EN = {
    "severity": {
        "Uitsluitend materiele schade": "Property damage only",
        "Letsel": "Injury",
        "Dodelijk": "Fatal",
    },
    "party_1_type": PARTY_TYPES,
    "party_2_type": PARTY_TYPES,
    "party_1_type_other": PARTY_OTHER,
    "party_2_type_other": PARTY_OTHER,
    "collision_type": {
        "Flank": "Side impact",
        "Kop/staart": "Rear-end",
        "Frontaal": "Head-on",
        "Eenzijdig": "Single-vehicle",
        "Voetganger": "Pedestrian",
        "Vast voorwerp": "Fixed object",
        "Los voorwerp": "Loose object",
        "Geparkeerd voertuig": "Parked vehicle",
        "Dier": "Animal",
        "Onbekend": "Unknown",
    },
    "location_match_level": {
        "Ongeval exact gekoppeld op wegvak of junctie aan BN.": "Exact road segment or junction",
        "Ongeval gekoppeld op kruispuntniveau.": "Intersection level",
        "Ongeval gekoppeld op straat niveau.": "Street level",
        "Ongeval gekoppeld op gemeente niveau.": "Municipality level",
        # codes used in the raw BRON export (load_bron.py)
        "E": "Exact road segment or junction",
        "K": "Intersection level",
        "S": "Street level",
        "G": "Municipality level",
        "H": "Hectometer post level",
    },
    "road_layout": {
        "Rechte weg": "Straight road",
        "Rechte weg, gescheiden rijbanen": "Straight road, dual carriageway",
        "Bocht": "Bend",
        "Kruispunt, 3 takken": "Intersection, 3 arms",
        "Kruispunt, 4 takken": "Intersection, 4 arms",
        "Rotonde": "Roundabout",
        "Invoegstrook op (auto)snelweg": "Motorway entry lane",
        "Uitvoegstrook op (auto)snelweg": "Motorway exit lane",
    },
    "built_up_area": {"Binnen": "Inside", "Buiten": "Outside"},
    "street_lighting": {"Brandend": "On", "Niet brandend": "Off", "Niet aanwezig": "Not present"},
    "road_pavement": {
        "Overig asfalt": "Asphalt (other)",
        "ZOAB": "Porous asphalt",
        "Klinkers": "Paving bricks",
        "Beton": "Concrete",
        "Onverhard": "Unpaved",
        "Grind tegels": "Gravel tiles",
        "Hout tegels": "Wooden tiles",
    },
    "visibility_distance": {
        "Onbeperkt (meer dan 200m)": "Unlimited (over 200 m)",
        "Beperkt (tot 200m)": "Limited (up to 200 m)",
        "Ernstig beperkt (tot 50m)": "Severely limited (up to 50 m)",
    },
    "road_surface": {"Droog": "Dry", "Nat": "Wet", "Sneeuw/ijzel": "Snow/ice"},
    "light_condition": {"Daglicht": "Daylight", "Duisternis": "Darkness", "Schemer": "Twilight"},
    "weather": {
        "Droog": "Dry",
        "Regen": "Rain",
        "Mist": "Fog",
        "Harde windstoten": "Strong gusts",
        "Sneeuw/Hagel": "Snow/hail",
        "Droog/Harde windstoten": "Dry/strong gusts",
        "Droog/Mist": "Dry/fog",
        "Harde windstoten/Mist": "Strong gusts/fog",
        "Harde windstoten/Regen": "Strong gusts/rain",
        "Harde windstoten/Sneeuw/Hagel": "Strong gusts/snow/hail",
        "Harde windstoten/Regen/Sneeuw/Hagel": "Strong gusts/rain/snow/hail",
        "Mist/Regen": "Fog/rain",
        "Mist/Sneeuw/Hagel": "Fog/snow/hail",
        "Mist/Regen/Sneeuw/Hagel": "Fog/rain/snow/hail",
        "Regen/Sneeuw/Hagel": "Rain/snow/hail",
    },
    "special_traffic_measure": {
        "VOP": "Zebra crossing",
        "Andere oversteekplaats": "Other crossing",
        "VRI werkend": "Traffic lights working",
    },
    "special_traffic_measure_other": {
        "Haaientanden": "Give-way markings",
        "Matrixbord snelheid 50km/u": "Matrix sign 50 km/h",
        "Slagboom": "Barrier",
        "Snelheidsbeperking": "Speed restriction",
        "Snelheidsbeperking bord": "Speed restriction (sign)",
        "Snelheidsbeperking matrix": "Speed restriction (matrix sign)",
        "Verkeersregelaars": "Traffic controllers",
        "WIU": "Roadworks",
    },
    "special_infrastructure": {
        "Tunnel": "Tunnel",
        "Brug/viaduct": "Bridge/viaduct",
        "Bus-/Tramhalte": "Bus/tram stop",
        "Tankstation": "Petrol station",
        "Spoorwegovergang": "Level crossing",
        "Parkeervoorziening": "Parking facility",
        "Versmalling": "Road narrowing",
    },
    "temporary_situation": {
        "Ander ongeval": "Another accident",
        "File": "Traffic jam",
        "Tijd. afsluiting(deels/geheel ": "Temporary closure (partial/full)",
        "Tijd. afsluiting(deels/geheel van rijbaan/fietspad/trottoir": "Temporary closure (partial/full)",
        "Werk in uitvoering": "Roadworks",
    },
    "is_current": YES_NO,
    "alcohol_indicated": YES_NO,
    "road_authority": {
        "Gemeente": "Municipality",
        "Rijk": "National (Rijkswaterstaat)",
        "Provincie": "Province",
        "Waterschap": "Water board",
        "Overig": "Other",
    },
    "province": {
        "Noord-Holland": "North Holland",
        "Zuid-Holland": "South Holland",
        "Noord-Brabant": "North Brabant",
        "Utrecht": "Utrecht",
        "Gelderland": "Gelderland",
        "Overijssel": "Overijssel",
        "Limburg": "Limburg",
        "Groningen": "Groningen",
        "Friesland": "Friesland",
        "Drenthe": "Drenthe",
        "Flevoland": "Flevoland",
        "Zeeland": "Zeeland",
    },
}

NORMALISE_FIRST = ["party_1_type_other", "party_2_type_other"]


def normalise_text(s):
    """Upper-case free text and strip whitespace / encoding artefacts (e.g. 'FATBIKEÂ\xa0')."""
    return (s.str.replace("\xa0", " ", regex=False)
             .str.replace("Â", "", regex=False)
             .str.strip()
             .str.upper())


def translate(df):
    """Rename columns and translate category values using COLUMNS_EN and VALUES_EN.

    Columns that are not in df (e.g. the alcohol indication, which the raw export lacks) are skipped.
    """
    out = df.rename(columns=COLUMNS_EN)
    for col in NORMALISE_FIRST:
        if col in out:
            out[col] = normalise_text(out[col])
    for col, mapping in VALUES_EN.items():
        if col in out:
            out[col] = out[col].map(mapping).where(lambda t: t.notna(), out[col])  # unmapped values are kept as-is
    return out


# ---------------------------------------------------------------------------
# 30 km/h street segments file
# ---------------------------------------------------------------------------
SEGMENT_COLUMNS_EN = {
    "Wegvak_id": "road_segment_id",
    "Street": "street_name",
    "District": "district",
    "Wegtype_old": "road_type_before",
    "Wegtype_new": "road_type_after",
    "Change": "change",
    "MAX_SNELHEID_source_field": "speed_limit_source",
    "Length_km": "length_km",
}

ROAD_TYPES = {
    "GOW50": "Distributor road 50 km/h",  # GOW = gebiedsontsluitingsweg
    "GOW30": "Distributor road 30 km/h",
    "ETW30": "Access road 30 km/h",       # ETW = erftoegangsweg
}

SEGMENT_VALUES_EN = {
    "road_type_before": ROAD_TYPES,
    "road_type_after": ROAD_TYPES,
    "change": {
        "50 -> 30 (GOW30 distributor road)": "50→30 distributor road",
        "50 -> 30 (ETW30 access road)": "50→30 access road",
        "stayed 50 (GOW50)": "Stayed 50 (control)",
    },
}


def translate_segments(df):
    """Rename columns and translate values of the 30 km/h segments file."""
    out = df.rename(columns=SEGMENT_COLUMNS_EN)
    for col, mapping in SEGMENT_VALUES_EN.items():
        out[col] = out[col].map(mapping).fillna(out[col])
    return out
