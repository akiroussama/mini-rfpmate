"""Défi S1 technique · Les tests. Rien à modifier ici.

    uv run pytest defis/s1_technique_paquets
"""

import pytest

from .document import ECHEANCE, PAGE_DE_L_ECHEANCE, PAGE_TROP_LONGUE, pages
from .paquets import TAILLE_MAX, Morceau, decouper, estimer, texte_du_paquet


def taille(paquet: list[Morceau]) -> int:
    return sum(len(morceau.texte) for morceau in paquet)


def a_plat(paquets: list[list[Morceau]]) -> list[Morceau]:
    return [morceau for paquet in paquets for morceau in paquet]


# --- decouper, sur de petits exemples ---


def test_des_pages_qui_tiennent_ensemble_font_un_seul_paquet():
    assert decouper(["aaaa", "bbb"], taille_max=7) == [[Morceau(1, "aaaa"), Morceau(2, "bbb")]]


def test_une_page_qui_ne_tient_plus_ouvre_le_paquet_suivant():
    assert decouper(["aaaa", "bbb", "cc", "dddd"], taille_max=7) == [
        [Morceau(1, "aaaa"), Morceau(2, "bbb")],
        [Morceau(3, "cc"), Morceau(4, "dddd")],
    ]


def test_un_paquet_se_remplit_dans_l_ordre_sans_revenir_en_arriere():
    # « c » tiendrait dans le premier paquet, mais « bbbbbb » est passée avant : l'ordre prime.
    assert decouper(["aaaa", "bbbbbb", "c"], taille_max=7) == [
        [Morceau(1, "aaaa")],
        [Morceau(2, "bbbbbb"), Morceau(3, "c")],
    ]


def test_une_page_trop_longue_est_coupee_apres_un_saut_de_ligne():
    assert decouper(["ligne 1\nligne 2\nligne 3\n"], taille_max=10) == [
        [Morceau(1, "ligne 1\n")],
        [Morceau(1, "ligne 2\n")],
        [Morceau(1, "ligne 3\n")],
    ]


def test_la_coupe_se_fait_au_dernier_saut_de_ligne_qui_tient():
    assert decouper(["ab\ncd\nefghij"], taille_max=8) == [[Morceau(1, "ab\ncd\n")], [Morceau(1, "efghij")]]


def test_sans_saut_de_ligne_la_page_est_coupee_net():
    assert decouper(["abcdefghijk"], taille_max=5) == [
        [Morceau(1, "abcde")],
        [Morceau(1, "fghij")],
        [Morceau(1, "k")],
    ]


def test_le_reste_d_une_page_coupee_partage_son_paquet_avec_la_page_suivante():
    assert decouper(["abcdefg", "hi"], taille_max=5) == [
        [Morceau(1, "abcde")],
        [Morceau(1, "fg"), Morceau(2, "hi")],
    ]


def test_une_page_vide_ne_donne_aucun_morceau():
    assert decouper(["aa", "", "bb"], taille_max=10) == [[Morceau(1, "aa"), Morceau(3, "bb")]]
    assert decouper([]) == []
    assert decouper(["", ""]) == []


@pytest.mark.parametrize("taille_max", [0, -1])
def test_un_seuil_impossible_est_refuse(taille_max):
    with pytest.raises(ValueError):
        decouper(["aaaa"], taille_max=taille_max)


def test_le_seuil_par_defaut_est_celui_de_la_vraie_app():
    assert TAILLE_MAX == 30_000
    assert [taille(paquet) for paquet in decouper(["x" * 30_001])] == [30_000, 1]
    assert [taille(paquet) for paquet in decouper(["x" * 30_000])] == [30_000]


# --- decouper, sur le document d'essai ---


def test_aucun_paquet_ne_depasse_le_seuil():
    paquets = decouper(pages())
    assert len(paquets) > 1
    assert all(0 < taille(paquet) <= TAILLE_MAX for paquet in paquets)


def test_rien_n_est_perdu_rien_n_est_ajoute_l_ordre_est_garde():
    document = pages()
    morceaux = a_plat(decouper(document))
    assert "".join(morceau.texte for morceau in morceaux) == "".join(document)
    assert [morceau.page for morceau in morceaux] == sorted(morceau.page for morceau in morceaux)
    for numero, page in enumerate(document, start=1):
        assert "".join(morceau.texte for morceau in morceaux if morceau.page == numero) == page


def test_seule_la_page_trop_longue_est_coupee_et_seulement_en_fin_de_ligne():
    morceaux = a_plat(decouper(pages()))
    par_page = {}
    for morceau in morceaux:
        par_page.setdefault(morceau.page, []).append(morceau.texte)
    assert [numero for numero, textes in par_page.items() if len(textes) > 1] == [PAGE_TROP_LONGUE]
    assert all(texte.endswith("\n") for texte in par_page[PAGE_TROP_LONGUE])


def test_les_paquets_sont_remplis_autant_que_possible():
    paquets = decouper(pages())
    # Le premier morceau d'un paquet ne tenait pas dans le paquet d'avant.
    for avant, apres in zip(paquets, paquets[1:]):
        assert taille(avant) + len(apres[0].texte) > TAILLE_MAX


def test_la_date_limite_n_est_que_dans_un_paquet():
    paquets = decouper(pages())
    porteurs = [paquet for paquet in paquets if ECHEANCE in texte_du_paquet(paquet)]
    assert len(porteurs) == 1
    assert PAGE_DE_L_ECHEANCE in [morceau.page for morceau in porteurs[0]]


# --- estimer ---


def test_l_estimation_compte_la_consigne_et_le_texte_qui_part():
    paquet = [Morceau(1, "a" * 13), Morceau(2, "b" * 10)]
    # Ce qui part : « [page 1]\n » + 13 + « \n\n » + « [page 2]\n » + 10, soit 43 caractères. Avec 5 de consigne : 48.
    assert len(texte_du_paquet(paquet)) == 43
    assert estimer(paquet, "abcde") == 12
    assert estimer(paquet, "abcdef") == 13  # 49 caractères : arrondi au-dessus


def test_l_estimation_grandit_avec_le_paquet():
    paquets = decouper(pages())
    estimations = [estimer(paquet, "Tu relèves des champs.") for paquet in paquets]
    assert all(estimation > 0 for estimation in estimations)
    assert max(estimations) <= (TAILLE_MAX + 2_000) // 4
