"""Build one flat accident table per year from the raw BRON export in ``2023-2025/``.

The raw export is relational: coded accident records (``Ongevallengegevens/ongevallen.txt``),
parties (``partijen.txt``), code lists (``ReferentiebestandenOngevallen/*.txt``) and the NWB road
network (``Netwerkgegevens/*.txt``). ``load_year`` joins these into a table with the **same Dutch
column names and values as ongevallen_2023.csv / ongevallen_2024.csv**, so that
``translations.translate()`` can be applied to it unchanged.

Differences from the CSVs:

* ``x`` / ``y`` (RD New coordinates, from ``puntlocaties.txt``) instead of a WKT ``shape`` string.
* ``wegvak_id`` is filled for every accident located on a road segment, including the ones
  located by hectometer post (the CSVs leave those empty).
* ``straatnaam`` comes from the NWB road network, so it is only known for accidents on a road
  segment. Accidents at a junction get the segments and street names that meet at that junction
  instead (``junction_wvk_ids`` / ``junction_streets``). The CSVs used a police-recorded street
  name that is not part of the raw export.
* Not in the raw export, so left out: the alcohol indication and Rijkswaterstaat service/district
  names (none of them are used in the analysis).
"""

import struct
from pathlib import Path

import numpy as np
import pandas as pd

ACCIDENT_COLS = [
    "VKL_NUMMER", "JAAR_VKL", "AP3_CODE", "ANTL_PTJ", "AOL_ID", "NIVEAUKOP", "WSE_ID", "BEBKOM",
    "MAXSNELHD", "WVL_ID", "WVG_ID", "WDK_ID", "LGD_ID", "ZAD_ID", "WGD_CODE_1", "WGD_CODE_2",
    "BZD_ID_VM1", "BZD_VM_AN", "BZD_ID_IF1", "BZD_IF_AN", "BZD_ID_TA1", "BZD_TA_AN",
    "JTE_ID", "WVK_ID", "HECTOMETER", "FK_VELD5", "GME_NAAM", "PVE_NAAM",
]

# Weather codes (no reference file in the export; checked against ongevallen_2023.csv)
WEATHER = {"D": "Droog", "H": "Harde windstoten", "M": "Mist", "R": "Regen", "S": "Sneeuw/Hagel"}
BUILT_UP = {"BI": "Binnen", "BU": "Buiten"}
ROAD_AUTHORITY = {"G": "Gemeente", "R": "Rijk", "P": "Provincie", "W": "Waterschap", "T": "Overig"}
# A junction can belong to several authorities; the CSVs report the highest one in this order
JUNCTION_AUTHORITY = [("WBRSRT_R", "Rijk"), ("WBRSRT_P", "Provincie"), ("WBRSRT_G", "Gemeente"),
                      ("WBRSRT_W", "Waterschap"), ("WBRSRT_T", "Overig")]


def _ref(folder, name, key, label):
    """Code -> label lookup from one of the reference files."""
    t = pd.read_csv(Path(folder) / "ReferentiebestandenOngevallen" / f"{name}.txt")
    return t.set_index(key)[label]


def _weather(c1, c2):
    names = [WEATHER.get(c) for c in (c1, c2) if isinstance(c, str) and c]
    names = sorted({n for n in names if n})
    return "/".join(names) if names else np.nan


def load_year(folder):
    """Flat accident table for one year folder, e.g. ``2023-2025/01-01-2025_31-12-2025``."""
    folder = Path(folder)
    net = folder / "Netwerkgegevens"

    acc = pd.read_csv(folder / "Ongevallengegevens" / "ongevallen.txt",
                      usecols=ACCIDENT_COLS, low_memory=False)
    year = int(acc["JAAR_VKL"].iloc[0])

    # --- code lists -------------------------------------------------------------------
    out = pd.DataFrame({
        "FID": [f"bron_{year}.{i}" for i in range(len(acc))],
        "verkeersongeval_nummer": acc["VKL_NUMMER"],
        "jaar_ongeval": acc["JAAR_VKL"],
        "verkeersongeval_afloop": acc["AP3_CODE"].map(_ref(folder, "aflopen3", "AP3_CODE", "AP3_OMS")),
        "aantal_partijen": acc["ANTL_PTJ"],
        "aard_ongeval": acc["AOL_ID"].map(_ref(folder, "aardongevallen", "AOL_ID", "AOL_OMS")),
        "niveau_koppelen": acc["NIVEAUKOP"],
        # the 2023 code list has "Kruispunt  3 takken" where later years have "Kruispunt, 3 takken"
        "wegsituatie": acc["WSE_ID"].map(_ref(folder, "wegsituaties", "WSE_ID", "WSE_OMS"))
                                    .str.replace(r"\s{2,}", ", ", regex=True),
        "bebouwde_kom": acc["BEBKOM"].map(BUILT_UP),
        "maximum_snelheid": acc["MAXSNELHD"],
        "wegverlichting": acc["WVL_ID"].map(_ref(folder, "wegverlichtingen", "WVL_ID", "WVL_OMS")),
        "wegverharding": acc["WVG_ID"].map(_ref(folder, "wegverhardingen", "WVG_ID", "WVG_OMS")),
        "wegdek": acc["WDK_ID"].map(_ref(folder, "wegdekken", "WDK_ID", "WDK_OMS")),
        "lichtgesteldheid": acc["LGD_ID"].map(_ref(folder, "lichtgesteldheden", "LGD_ID", "LGD_OMS")),
        "zichtafstand": acc["ZAD_ID"].map(_ref(folder, "zichtafstanden", "ZAD_ID", "ZAD_OMS")),
        "weersgesteldheid": [_weather(a, b) for a, b in zip(acc["WGD_CODE_1"], acc["WGD_CODE_2"])],
    })
    bzd = _ref(folder, "bijzonderheden", "BZD_ID", "BZD_OMS")
    for col, code, other in [("bijz_verkeersmaatregel", "BZD_ID_VM1", "BZD_VM_AN"),
                             ("bijz_infrastructuur", "BZD_ID_IF1", "BZD_IF_AN"),
                             ("bijz_tijdelijke_aard", "BZD_ID_TA1", "BZD_TA_AN")]:
        out[col] = acc[code].map(bzd)
        out[f"{col}_overig"] = acc[other].replace("", np.nan)

    # --- parties 1 and 2 ----------------------------------------------------------------
    objecttypes = _ref(folder, "objecttypes", "OTE_ID", "OTE_OMS")
    parties = pd.read_csv(folder / "Ongevallengegevens" / "partijen.txt",
                          usecols=["VKL_NUMMER", "NUMMER", "OTE_ID", "OTE_AN"], low_memory=False)
    for n in (1, 2):
        p = parties[parties["NUMMER"] == n].drop_duplicates("VKL_NUMMER").set_index("VKL_NUMMER")
        out[f"partij_{n}_objecttype"] = acc["VKL_NUMMER"].map(p["OTE_ID"]).map(objecttypes)
        out[f"partij_{n}_objecttype_overig"] = acc["VKL_NUMMER"].map(p["OTE_AN"]).replace("", np.nan)

    # --- location -----------------------------------------------------------------------
    out["junctie_id"] = acc["JTE_ID"]
    out["wegvak_id"] = acc["WVK_ID"]
    out["hectometer"] = acc["HECTOMETER"]

    wvk_cols = pd.read_csv(net / "wegvakken.txt", nrows=0).columns
    town_col = "WPS_NAMNEN" if "WPS_NAMNEN" in wvk_cols else "WPSNAAM"
    wvk = pd.read_csv(net / "wegvakken.txt", low_memory=False,
                      usecols=["WVK_ID", "JTE_ID_BEG", "JTE_ID_END", "WEGBEHSRT", "STT_NAAM", town_col])
    seg = wvk[wvk["WVK_ID"].isin(acc["WVK_ID"].dropna())].set_index("WVK_ID")
    out["straatnaam"] = acc["WVK_ID"].map(seg["STT_NAAM"])
    out["woonplaats"] = acc["WVK_ID"].map(seg[town_col])

    jte = pd.read_csv(net / "juncties.txt", low_memory=False,
                      usecols=["JTE_ID"] + [c for c, _ in JUNCTION_AUTHORITY])
    jte = jte[jte["JTE_ID"].isin(acc["JTE_ID"].dropna())].set_index("JTE_ID")
    jte_authority = pd.Series(np.select([jte[c].eq("J") for c, _ in JUNCTION_AUTHORITY],
                                        [a for _, a in JUNCTION_AUTHORITY], default=None),
                              index=jte.index)
    out["wegbeheerder"] = (acc["WVK_ID"].map(seg["WEGBEHSRT"]).map(ROAD_AUTHORITY)
                           .fillna(acc["JTE_ID"].map(jte_authority)))

    # Road segments (and their street names) that meet at each junction accident
    ends = pd.concat([wvk[["JTE_ID_BEG", "WVK_ID", "STT_NAAM"]].rename(columns={"JTE_ID_BEG": "JTE_ID"}),
                      wvk[["JTE_ID_END", "WVK_ID", "STT_NAAM"]].rename(columns={"JTE_ID_END": "JTE_ID"})])
    ends = ends[ends["JTE_ID"].isin(acc["JTE_ID"].dropna())]
    out["junction_wvk_ids"] = acc["JTE_ID"].map(ends.groupby("JTE_ID")["WVK_ID"].agg(lambda s: tuple(sorted(set(s)))))
    out["junction_streets"] = acc["JTE_ID"].map(
        ends.dropna(subset=["STT_NAAM"]).groupby("JTE_ID")["STT_NAAM"].agg(lambda s: tuple(sorted(set(s)))))

    pts = pd.read_csv(net / "puntlocaties.txt", low_memory=False)
    pts = pts[pts["FK_VELD5"].isin(acc["FK_VELD5"])].drop_duplicates("FK_VELD5").set_index("FK_VELD5")
    out["x"] = acc["FK_VELD5"].map(pts["X_COORD"])
    out["y"] = acc["FK_VELD5"].map(pts["Y_COORD"])

    out["gemeente"] = acc["GME_NAAM"]
    out["provincie"] = acc["PVE_NAAM"]
    return out


def load_all(base="2023-2025"):
    """Concatenate every year folder (``DD-MM-YYYY_DD-MM-YYYY``) under ``base``."""
    folders = sorted(p for p in Path(base).iterdir() if p.is_dir() and "_" in p.name)
    return pd.concat([load_year(f) for f in folders], ignore_index=True)


# NWB street name -> name used in amsterdam-30kmh-segments.csv, where the two differ
# (abbreviations, accents, capitals, bridge numbers). Checked by hand against the NWB name list.
STREET_ALIASES = {
    "Tweede Hugo de Grootstraat": "2e Hugo de Grootstraat",
    "Abram Dudok van Heelstraat": "Abram Dudok van Heelstr",
    "Admiraal De Ruijterweg": "Admiraal de Ruijterweg",
    "Arent Janszoon Ernststraat": "Arent Janszoon Ernststr",
    "Atatürk": "Ataturk",
    "Australiëhavenweg": "Australiehavenweg",
    "Baron Schimmelpenninck van der Oyeweg": "Bar S vd Oyewg",
    "BERGWIJKDREEF": "Bergwijkdreef",
    "BERLAGEBRUG 0423": "Berlagebrug",
    "BROEKERMEERDIJK": "Broekmeerdijk",
    "Burgemeester De Vlugtlaan": "Burg De Vlugtlaan",
    "Burgemeester Rendorpstraat": "Burg Rendorpstraat",
    "Burgemeester Van Leeuwenlaan": "Burg Van Leeuwenlaan",
    "Burgemeester Van Tienhovengracht": "Burg Van Tienhovengracht",
    "Burgemeester Van de Pollstraat": "Burg Van de Pollstraat",
    "Burgemeester Vening Meineszlaan": "Burg Vening Meineszlaan",
    "Burgemeester Röellstraat": "Burgemeester Roellstraat",
    "Eerste Constantijn Huygensstraat": "E Constantijn Huygensstr",
    "Frederik Hendrikplantsoen": "Frederik Hendrikplnts",
    "Groen van Prinstererstraat": "Groen van Prinstererstr",
    "HAARLEMMERMEERCIRCUIT": "Haarlemmermeercircuit",
    "Isaäc Asscherpad": "Isaac Asscherpad",
    "JAVABRUG": "Javabrug",
    "Joan Melchior Kemperstraat": "Joan Melchior Kemperstr",
    "Jonas Daniël Meijerplein": "Jonas Daniel Meijerplein",
    "Korte 's-Gravesandestraat": "Korte `s-Gravesandestr",
    "Mr.J.C.Bührmannlaan": "Meester J C Buhrmannlaan",
    "MUSEUMBRUG 0082": "Museumbrug",
    "NW AMSTELBRUG 0101": "Nieuwe Amstelbrug",
    "ODEBRUG": "Odebrug",
    "OOSTOEVER NOORDZIJDE": "Oostoever Noordzijde",
    "Paul van Vlissingenstraat": "Paul van Vlissingenstr",
    "Ruys de Beerenbrouckstraat": "Ruys de Beerenbrouckstr",
    "TORONTOBRUG 0350": "Torontobrug",
    "WETERINGCIRCUIT": "Weteringcircuit",
    "Willem Schermerhornstraat": "Willem Schermerhornstr",
    "'s-Gravendijkdreef": "`s-Gravendijkdreef",
    "'s-Gravesandeplein": "`s-Gravesandeplein",
    "'s-Gravesandestraat": "`s-Gravesandestraat",
}


def nwb_streets(base="2023-2025", municipality="Amsterdam"):
    """Road segment ID -> NWB street name for one municipality, for every year's road network.

    Used to match the street names in the 30 km/h segments file (some of which are abbreviated,
    e.g. "Burg De Vlugtlaan") to the full NWB names (e.g. "Burgemeester De Vlugtlaan").
    """
    frames = []
    for folder in sorted(p for p in Path(base).iterdir() if p.is_dir() and "_" in p.name):
        w = pd.read_csv(folder / "Netwerkgegevens" / "wegvakken.txt", low_memory=False,
                        usecols=["WVK_ID", "STT_NAAM", "GME_NAAM"])
        w = w[w["GME_NAAM"] == municipality]
        frames.append(w[["WVK_ID", "STT_NAAM"]].assign(year=int(folder.name[-4:])))
    return pd.concat(frames, ignore_index=True).rename(
        columns={"WVK_ID": "road_segment_id", "STT_NAAM": "street_name"})


def nwb_lines(folder, wvk_ids):
    """Road segment ID -> (n, 2) array of RD New x/y vertices, from ``wegvakgeografie.shp``.

    Reads the shapefile directly (no geopandas needed). Only the year folders that ship the
    shapefile can be used (2023 and 2025). The .dbf has one field, FK_VELD1 = the road segment ID
    padded to 10 digits followed by its start date; record i of the .dbf is shape i of the .shp.
    """
    base = Path(folder) / "Netwerkgegevens" / "wegvakgeografie"
    with open(f"{base}.dbf", "rb") as f:
        n, header_len, rec_len = struct.unpack("<IHH", f.read(12)[4:12])
    dbf = np.memmap(f"{base}.dbf", dtype="S1", mode="r", offset=header_len, shape=(n, rec_len))
    ids = dbf[:, 1:11].copy().view("S10").ravel().astype(np.int64)   # byte 0 is the deletion flag
    wanted = np.flatnonzero(np.isin(ids, np.asarray(list(wvk_ids), dtype=np.int64)))

    shx = np.memmap(f"{base}.shx", dtype=">i4", mode="r", offset=100, shape=(n, 2))  # offset, length
    shp = np.memmap(f"{base}.shp", dtype="u1", mode="r")
    lines = {}
    for i in wanted:
        start = int(shx[i, 0]) * 2 + 8                     # offsets are in 16-bit words; skip record header
        shape_type, = struct.unpack_from("<i", shp, start)
        if shape_type == 0:                                # null shape
            continue
        n_parts, n_points = struct.unpack_from("<ii", shp, start + 36)
        xy = np.frombuffer(shp, "<f8", count=2 * n_points, offset=start + 44 + 4 * n_parts)
        lines[int(ids[i])] = xy.reshape(-1, 2).copy()
    return lines
