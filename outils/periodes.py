# Périodes affichées dans la fiche en plus des dates : temps de construction, de conception, présidence…
# n° de fiche -> (libellé, début, fin). Fin : une date ou "en cours".
from lot_presidents import PERIODES_PRESIDENTS
from lot_politiques import PERIODES_PM
from lot_rois import PERIODES_ROIS

C, CO = 'Construction', 'Conception'
PERIODES = {
    # Paquebots et navires de croisière : de la pose de la quille (ou de la découpe de la première tôle) à la livraison
    1204: (C, '1904', '1907'),                 # Lusitania
    1205: (C, '1904', '1907'),                 # Mauretania
    1206: (C, '1908-12-16', '1911-05-31'),     # Olympic
    1207: (C, '1909-03-31', '1912-04-02'),     # Titanic
    1210: (C, '1931-01-26', '1935-05'),        # Normandie
    1211: (C, '1930-12', '1936-03'),           # Queen Mary
    1212: (C, '1936-12', '1940-02'),           # Queen Elizabeth
    1213: (C, '1950', '1952'),                 # SS United States
    1215: (C, '1957-10-07', '1962-01'),        # France (1962)
    1218: (C, '1965-07-05', '1969-04'),        # Queen Elizabeth 2
    1232: (C, '2002-01', '2003-12-22'),        # Queen Mary 2
    1234: (C, '2007-09', '2009-10-28'),        # Oasis of the Seas
    1245: (C, '2021-06', '2023-11-27'),        # Icon of the Seas
    # Avions : du lancement du programme au premier vol
    1028: (CO, '1965-02', '1967-04-09'),       # Boeing 737
    1031: (CO, '1966-04', '1969-02-09'),       # Boeing 747
    1032: (CO, '1962-11-29', '1969-03-02'),    # Concorde
    1036: (CO, '1969-05-29', '1972-10-28'),    # Airbus A300
    1039: (CO, '1984-03', '1987-02-22'),       # Airbus A320
    1042: (CO, '1990-10', '1994-06-12'),       # Boeing 777
    1043: (CO, '2000-12-19', '2005-04-27'),    # Airbus A380
    1044: (CO, '2004-04', '2009-12-15'),       # Boeing 787
    1045: (CO, '2006-12', '2013-06-14'),       # Airbus A350
    1147: (CO, '2001-10-26', '2006-12-15'),    # F-35
    1150: (CO, '2015-10-27', '2023-11-10'),    # B-21
}
PERIODES.update(PERIODES_PRESIDENTS)
PERIODES.update(PERIODES_PM)
PERIODES.update(PERIODES_ROIS)
