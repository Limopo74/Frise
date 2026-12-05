# Monnaie et économie (rubrique 30 du tableau des 100 catégories) : pièces, banques, bourses, impôts et institutions.
# Les crises sont dans Grandes crises économiques, l'arrivée de l'euro dans Histoire de France. Sources : Wikipédia en français.
# Numéros 19801 et suivants.
from urllib.parse import quote

MO = 'Monnaie et économie'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_MO = [
    (19801, MO, 'Les tablettes comptables de Sumer', '-3200', None, True, 2, False, "Les premiers écrits connus servent à compter les sacs d'orge et les têtes de bétail.", wp('Écriture cunéiforme')),
    (19802, MO, "Le Code d'Hammurabi", '-1750', None, True, 2, False, "Il fixe des salaires, des prix et des taux d'intérêt maximum, en argent ou en orge.", wp("Code de Hammurabi")),
    (19803, MO, 'Les cauris', '-1200', None, True, 1, False, "En Chine puis en Afrique, ces coquillages servent de monnaie pendant des siècles.", wp('Cauri')),
    (19804, MO, 'Premières pièces de monnaie', '-630', None, True, 4, False, "En Lydie, on frappe des pièces d'électrum, mélange naturel d'or et d'argent.", wp('Histoire de la monnaie')),
    (19805, MO, 'Les pièces de Crésus', '-550', None, True, 1, False, "Le roi de Lydie, riche comme Crésus, frappe les premières pièces d'or pur et d'argent pur.", wp('Crésus')),
    (19806, MO, 'La chouette d\'Athènes', '-510', None, True, 2, False, "La drachme d'argent à la chouette circule dans toute la Méditerranée.", wp('Drachme')),
    (19807, MO, 'Le denier romain', '-211', None, False, 2, False, "Pièce d'argent de la République, qui a donné son nom à l'argent (denaro, dinar).", wp('Denier')),
    (19808, MO, "La monnaie unique de l'empereur Qin", '-221', None, False, 2, False, "Le premier empereur de Chine impose une pièce ronde percée d'un trou carré.", wp('Ban liang')),
    (19809, MO, 'Premiers billets de banque', '1024', None, False, 3, False, "Sous les Song, l'État chinois émet le jiaozi, monnaie de papier.", wp('Jiaozi')),
    (19810, MO, 'Les foires de Champagne', '1150', '1300', True, 2, False, "Les marchands d'Italie et de Flandre s'y retrouvent ; on y règle les dettes par écrit.", wp('Foires de Champagne')),
    (19811, MO, 'Le florin de Florence', '1252', None, False, 2, False, "Pièce d'or si fiable qu'elle sert de référence dans toute l'Europe.", wp('Florin (monnaie)')),
    (19812, MO, 'La banque Médicis', '1397', '1494', False, 2, False, "Banquiers du pape, les Médicis ont des succursales de Londres à Genève et gouvernent Florence.", wp('Banque Médicis')),
    (19813, MO, 'La comptabilité en partie double', '1494', None, False, 2, False, "Luca Pacioli publie la méthode des marchands vénitiens : débit d'un côté, crédit de l'autre.", wp('Luca Pacioli')),
    (19814, MO, 'Le thaler', '1520', None, False, 1, False, "Pièce d'argent frappée à Joachimsthal, en Bohême ; elle a donné son nom au dollar.", wp('Thaler')),
    (19815, MO, "La Bourse d'Anvers", '1531', None, False, 1, False, "Premier bâtiment construit pour une bourse de commerce.", wp("Bourse d'Anvers")),
    (19816, MO, "La Banque d'Amsterdam", '1609', None, False, 1, False, "Elle garantit la valeur des pièces et devient le centre financier de l'Europe.", wp("Banque d'Amsterdam")),
    (19817, MO, "Premiers billets en Europe", '1661', None, False, 2, False, "La banque de Stockholm émet des billets ; elle fait faillite quelques années plus tard.", wp('Stockholms Banco')),
    (19818, MO, "Le café d'Edward Lloyd", '1688', None, False, 1, False, "À Londres, les armateurs et assureurs s'y retrouvent : naissance de la Lloyd's.", wp("Lloyd's of London")),
    (19819, MO, "Création de la Banque d'Angleterre", '1694-07-27', None, False, 2, False, "Créée pour prêter au roi en guerre, elle devient le modèle des banques centrales.", wp("Banque d'Angleterre")),
    (19820, MO, 'La Richesse des nations', '1776-03-09', None, False, 3, False, "Adam Smith explique la division du travail et la « main invisible » du marché.", wp('Recherches sur la nature et les causes de la richesse des nations')),
    (19821, MO, 'Le dollar américain', '1792-04-02', None, False, 2, False, "Le Coinage Act crée le dollar et la Monnaie des États-Unis.", wp('Dollar américain')),
    (19822, MO, "L'accord de Buttonwood", '1792-05-17', None, False, 2, False, "Sous un platane de Wall Street, 24 courtiers fondent ce qui deviendra la Bourse de New York.", wp('New York Stock Exchange')),
    (19823, MO, 'Création de la Banque de France', '1800-01-18', None, False, 2, False, "Voulue par Bonaparte pour remettre de l'ordre dans la monnaie après la Révolution.", wp('Banque de France')),
    (19824, MO, 'Le franc germinal', '1803-03-28', None, False, 2, False, "Un franc vaut 5 grammes d'argent : sa valeur reste stable plus d'un siècle.", wp('Franc germinal')),
    (19825, MO, "La caisse d'épargne de Paris", '1818-05-22', None, False, 1, False, "Pour que les ouvriers mettent de côté ; son livret d'épargne est l'ancêtre du livret A.", wp("Caisse d'épargne")),
    (19826, MO, "L'étalon-or britannique", '1821', None, False, 2, False, "La livre sterling est convertible en or ; le monde entier suivra au XIXe siècle.", wp('Étalon-or')),
    (19827, MO, "L'Union latine", '1865-12-23', None, False, 1, False, "France, Belgique, Italie et Suisse frappent des pièces de même valeur, ancêtre lointain de l'euro.", wp('Union latine')),
    (19828, MO, 'Le Capital de Marx', '1867-09-14', None, False, 3, False, "Premier livre de sa critique du capitalisme et de l'exploitation des ouvriers.", wp('Le Capital')),
    (19829, MO, 'Premier salaire minimum', '1894', None, False, 1, False, "La Nouvelle-Zélande crée un système pour fixer des salaires minimum.", wp('Salaire minimum')),
    (19830, MO, "L'indice Dow Jones", '1896-05-26', None, False, 1, False, "Charles Dow publie la moyenne de douze grandes actions américaines.", wp('Dow Jones Industrial Average')),
    (19831, MO, 'La Réserve fédérale', '1913-12-23', None, False, 2, False, "Les États-Unis se dotent enfin d'une banque centrale, après la panique de 1907.", wp('Réserve fédérale des États-Unis')),
    (19832, MO, "L'impôt sur le revenu en France", '1914-07-15', None, False, 2, False, "Défendu par Joseph Caillaux, il est voté juste avant la guerre.", wp('Impôt sur le revenu en France')),
    (19833, MO, 'La pyramide de Ponzi', '1920', None, False, 1, False, "Charles Ponzi paie ses anciens clients avec l'argent des nouveaux, jusqu'à l'effondrement.", wp('Charles Ponzi')),
    (19834, MO, 'La Théorie générale de Keynes', '1936-02', None, False, 3, False, "L'État doit dépenser pour relancer l'économie quand le chômage frappe.", wp("Théorie générale de l'emploi, de l'intérêt et de la monnaie")),
    (19835, MO, 'Accords de Bretton Woods', '1944-07-22', None, False, 3, False, "44 pays fixent les monnaies au dollar, lui-même lié à l'or.", wp('Accords de Bretton Woods')),
    (19836, MO, 'Le FMI et la Banque mondiale', '1945-12-27', None, False, 2, False, "Les deux institutions nées à Bretton Woods commencent à fonctionner.", wp('Fonds monétaire international')),
    (19837, MO, 'Le GATT', '1947-10-30', None, False, 1, False, "23 pays signent à Genève un accord pour baisser les droits de douane.", wp('Accord général sur les tarifs douaniers et le commerce')),
    (19838, MO, 'La première carte de paiement', '1950-02', None, False, 2, False, "Le Diners Club naît à New York ; l'histoire du portefeuille oublié au restaurant serait une invention publicitaire.", wp('Diners Club')),
    (19839, MO, 'Le SMIG', '1950-02-11', None, False, 2, False, "La France crée un salaire minimum garanti ; il deviendra le SMIC en 1970.", wp('Salaire minimum interprofessionnel garanti')),
    (19840, MO, 'La TVA', '1954-04-10', None, False, 2, False, "Inventée en France par Maurice Lauré, elle est aujourd'hui utilisée dans plus de 160 pays.", wp('Taxe sur la valeur ajoutée')),
    (19841, MO, 'Le nouveau franc', '1960-01-01', None, False, 2, False, "100 anciens francs valent un nouveau franc ; beaucoup comptent encore en anciens francs.", wp('Nouveau franc')),
    (19842, MO, 'Le distributeur de billets', '1967-06-27', None, False, 2, False, "Le premier est installé devant une agence Barclays à Londres.", wp('Guichet automatique bancaire')),
    (19843, MO, 'La Carte bleue', '1967', None, False, 1, False, "Six banques françaises lancent la carte de paiement qui donnera son nom à toutes les autres.", wp('Carte bleue')),
    (19844, MO, 'Le Système monétaire européen', '1979-03-13', None, False, 1, False, "Les monnaies européennes se tiennent entre elles autour de l'écu, ancêtre de l'euro.", wp('Système monétaire européen')),
    (19845, MO, 'La Grameen Bank', '1983', None, False, 2, False, "Au Bangladesh, Muhammad Yunus prête de petites sommes aux pauvres, surtout aux femmes ; prix Nobel de la paix 2006.", wp('Grameen Bank')),
    (19846, MO, 'Le CAC 40', '1987-12-31', None, False, 1, False, "Indice des 40 grandes valeurs de la Bourse de Paris, base 1 000 ce jour-là.", wp('CAC 40')),
    (19847, MO, "L'Organisation mondiale du commerce", '1995-01-01', None, False, 2, False, "Elle remplace le GATT et arbitre les conflits commerciaux entre pays.", wp('Organisation mondiale du commerce')),
    (19848, MO, 'M-Pesa', '2007-03', None, False, 1, False, "Au Kenya, on paie et on envoie de l'argent par SMS, sans compte en banque.", wp('M-Pesa')),
    (19849, MO, 'Le bitcoin', '2009-01-03', None, False, 2, False, "Satoshi Nakamoto, dont on ignore l'identité, crée la première monnaie numérique sans banque.", wp('Bitcoin')),
    (19850, MO, 'Les taux négatifs', '2014-06-05', None, False, 1, False, "La Banque centrale européenne fait payer les banques qui déposent leur argent chez elle.", wp('Taux d\'intérêt négatif')),
]

NOUVELLES_FAMILLES_MO = {MO: 'tec'}

PAYS_MO = """
19801 IQ|19802 IQ|19803 CN|19804 TR|19805 TR|19806 GR|19807 IT|19808 CN|19809 CN|19810 FR|19811 IT|19812 IT|19813 IT
19814 CZ|19815 BE|19816 NL|19817 SE|19818 GB|19819 GB|19820 GB|19821 US|19822 US|19823 FR|19824 FR|19825 FR|19826 GB
19827 FR|19828 DE|19829 NZ|19830 US|19831 US|19832 FR|19833 US|19834 GB|19835 US|19836 US|19837 CH|19838 US|19839 FR
19840 FR|19841 FR|19842 GB|19843 FR|19844 EU|19845 BD|19846 FR|19847 CH|19848 KE|19850 EU
"""
