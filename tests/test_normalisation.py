import math
import pandas as pd
from src.ingest.app import normalize_name


def test_title_case_et_espaces():
    """Vérifie la mise en forme standard et la suppression des espaces inutiles."""
    assert normalize_name("  JASmINe   aGuIlaR ") == "Jasmine Aguilar"
    assert normalize_name("\t  jean  dupont\t") == "Jean Dupont"


def test_mc_et_o_apostrophe():
    """Vérifie les noms commençant par Mc et O'."""
    assert normalize_name("mcdonald") == "McDonald"
    assert normalize_name("MCARTHUR") == "McArthur"
    assert normalize_name("o'neil") == "O'Neil"
    assert normalize_name("  O'CONNOR ") == "O'Connor"


def test_caracteres_bizarres_et_virgules():
    """Vérifie la suppression des caractères parasites et des virgules isolées."""
    assert normalize_name("  maria ,  lopez") == "Maria Lopez"
    assert normalize_name(",,,  anna   ") == "Anna"


def test_valeurs_vides():
    """Vérifie que les valeurs vides ou None ne font pas planter la fonction."""
    assert normalize_name("") == ""
    assert normalize_name(None) == ""
    # pandas.NA transformé en str doit au moins ne pas provoquer d'erreur
    assert normalize_name(str(pd.NA)) != ""
