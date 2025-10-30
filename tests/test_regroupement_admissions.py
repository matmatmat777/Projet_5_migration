import pandas as pd
from src.ingest.app import group_patients

def test_groupement_simple_2_admissions_un_patient():
    # Jeu de données cohérent : seul le nom a besoin de normalisation.
    df = pd.DataFrame([
        {
            "Name": "Alice   Dupont",
            "Age": 30,
            "Gender": "Female",            # propre
            "Blood Type": "A+",            # propre
            "Hospital": "Saint-Louis",
            "Doctor": "Dr A",
            "Date of Admission": "2024-01-01",
        },
        {
            "Name": "  alice dupont ",
            "Age": 30,
            "Gender": "Female",            # même valeur
            "Blood Type": "A+",            # même valeur
            "Hospital": "Cochin",
            "Doctor": "Dr B",
            "Date of Admission": "2024-02-01",
        },
    ])

    grouped = group_patients(df)

    # Un seul patient (nom normalisé identique, age/gender/blood identiques)
    assert len(grouped) == 1

    row = grouped.iloc[0]
    assert row["Name"] == "Alice Dupont"
    assert row["Age"] == 30
    assert row["Gender"] == "Female"
    assert row["Blood Type"] == "A+"

    # Admissions agrégées
    admissions = row["Admissions"]
    assert isinstance(admissions, list) and len(admissions) == 2

    # On retrouve les hôpitaux comme champs d'admission (quel que soit le casing des clés)
    hospitals = sorted(a.get("Hospital") or a.get("hospital") for a in admissions)
    assert hospitals == ["Cochin", "Saint-Louis"]


def test_groupement_deux_patients_distincts():
    df = pd.DataFrame([
        {"Name": "Bob Martin", "Age": 40, "Gender": "Male",   "Blood Type": "B-", "Hospital": "A"},
        {"Name": "Bob Martin", "Age": 41, "Gender": "Male",   "Blood Type": "B-", "Hospital": "B"},  # âge différent => autre patient
        {"Name": "Élodie Dupré", "Age": 28, "Gender": "Female","Blood Type": "O+", "Hospital": "C"},
    ])
    grouped = group_patients(df)

    # Trois patients : (Bob,40), (Bob,41) et (Élodie,28)
    assert len(grouped) == 3

    # Chaque ligne a bien un tableau d'admissions
    assert all(isinstance(a, list) for a in grouped["Admissions"])

    # Vérifier que l’hôpital A est dans le groupe (Bob,40)
    bob40 = grouped[(grouped["Name"] == "Bob Martin") & (grouped["Age"] == 40)].iloc[0]
    assert any(adm.get("Hospital") == "A" or adm.get("hospital") == "A" for adm in bob40["Admissions"])
