# Glossary — One Computer Science Book 5 (University Year 3) in French

Written by the coordinator (claude-opus-5-5) on 2026-11-26 for the pilot run. New lines only; merged after Books 1–4 by
`draft/pilot-fr/merge_glossary.py`. A note in brackets gives the sense; never print the note.

00 | compiler phase | phase de compilation
00 | front end | partie avant
00 | back end | partie arrière
00 | token class | classe lexicale
00 | lexeme | lexème
00 | token | unité lexicale
00 | scanner | analyseur lexical
00 | span [of source text] | étendue
00 | scanner generator | générateur d'analyseurs lexicaux
00 | maximal munch | plus long préfixe
00 | priority rule | règle de priorité
00 | identifier | identificateur
00 | abstract syntax tree | arbre de syntaxe abstraite
00 | nullable | annulable
00 | first set | ensemble PREMIER
00 | follow set | ensemble SUIVANT
00 | predictive parsing table | table d'analyse prédictive
00 | ll(1) grammar | grammaire LL(1)
00 | left recursion | récursivité à gauche
00 | left factoring | factorisation à gauche
00 | recursive descent | descente récursive
00 | binding power | puissance de liaison
00 | precedence climbing | escalade des priorités
00 | panic-mode recovery | reprise en mode panique
00 | synchronising token | unité lexicale de synchronisation
00 | shift--reduce parsing | analyse par décalage--réduction
00 | handle [LR parsing] | manche
00 | lr(0) item | item LR(0)
00 | item closure | fermeture d'items
00 | goto function | fonction de transition
00 | viable prefix | préfixe viable
00 | lr(0) automaton | automate LR(0)
00 | slr table | table SLR
00 | shift--reduce conflict | conflit décalage--réduction
00 | reduce--reduce conflict | conflit réduction--réduction
00 | lr(1) item | item LR(1)
00 | lalr table | table LALR
00 | parser generator | générateur d'analyseurs syntaxiques
00 | reduce [LR action] | réduire
00 | accept [LR action] | accepter
00 | tree-walking interpreter | interpréteur par parcours d'arbre
00 | lexical scope | portée lexicale
00 | dynamic scope | portée dynamique
00 | binding occurrence | occurrence liante
00 | name resolution | résolution des noms
00 | static semantics | sémantique statique
00 | type checking | vérification de types
00 | error type | type erreur
00 | $\lambda$-terms | $\lambda$-termes
00 | abstraction | abstraction
00 | $\alpha$-equivalent | $\alpha$-équivalents
00 | capture-avoiding substitution | substitution sans capture
00 | de bruijn | de Bruijn
00 | redex | radical
00 | $\beta$-reduction | $\beta$-réduction
00 | normal form | forme normale
00 | evaluation strategy | stratégie d'évaluation
00 | normal-order reduction | réduction en ordre normal
00 | call by name | appel par nom
00 | call by value | appel par valeur
00 | lazy evaluation | évaluation paresseuse
00 | rewriting system | système de réécriture
00 | confluent | confluent
00 | church booleans | booléens de Church
00 | church numeral | entier de Church
00 | fixed-point combinator | combinateur de point fixe
00 | operational semantics | sémantique opérationnelle
00 | small-step semantics | sémantique à petits pas
00 | big-step semantics | sémantique à grands pas
00 | term rewriting system | système de réécriture de termes
00 | locally confluent | localement confluent
00 | terminating | terminant
00 | type system | système de types
00 | typing context | contexte de typage
00 | typing judgement | jugement de typage
00 | typing rule | règle de typage
00 | typing derivation | dérivation de typage
00 | simply typed $\lambda$-calculus | $\lambda$-calcul simplement typé
00 | safe [type system] | sûr
00 | progress | progrès
00 | preservation | préservation
00 | canonical forms | formes canoniques
00 | type variable | variable de type
00 | type scheme | schéma de type
00 | parametrically polymorphic | polymorphe paramétrique
00 | let-polymorphism | polymorphisme du let
00 | type substitution | substitution de types
00 | type equation | équation de types
00 | type inference | inférence de types
00 | principal type | type principal
00 | curry--howard correspondence | correspondance de Curry--Howard
00 | affine [type] | affine
00 | intermediate representation | représentation intermédiaire
00 | three-address code | code à trois adresses
00 | temporary | temporaire
00 | quadruple | quadruplet
00 | jumping code | code à sauts
00 | label generation | génération d'étiquettes
00 | back-patching | reprise arrière
00 | basic block | bloc de base
00 | leader [of a basic block] | tête
00 | instruction selection | sélection d'instructions
00 | code generator | générateur de code
00 | tile [instruction selection] | tuile
00 | naive allocator | allocateur naïf
00 | addresses [three-address code operands] | adresses
00 | virtual registers | registres virtuels
00 | layout [of a stack frame] | disposition
00 | optimal tiling | pavage optimal
00 | commutes | commute
00 | dataflow lattice | treillis de flot de données
00 | transfer function | fonction de transfert
00 | monotone framework | cadre monotone
00 | fixed point | point fixe
00 | least fixed point | plus petit point fixe
00 | worklist algorithm | algorithme à liste de travail
00 | live [variable] | vivante
00 | definition [of a variable in dataflow] | définition
00 | static single assignment form | forme SSA (affectation unique statique)
00 | $\phi$-function | fonction $\phi$
00 | dominates | domine
00 | dominance frontier | frontière de dominance
00 | constant propagation | propagation des constantes
00 | constant folding | repliement des constantes
00 | copy propagation | propagation des copies
00 | value numbering | numérotation des valeurs
00 | dead code | code mort
00 | register allocation | allocation de registres
00 | interference graph | graphe d'interférence
00 | spilled | déversée
00 | register coalescing | fusion de registres
00 | backward [analysis] | arrière
00 | liveness | vivacité
00 | reaches [a definition reaches] | atteint
00 | strictly [dominates] | strictement
00 | immediate dominator | dominateur immédiat
00 | iterated [dominance frontier] | itérée
00 | available [expression] | disponible
00 | dead-code elimination | élimination du code mort
00 | interfere | interfèrent
00 | spill cost | coût de déversement
00 | allocator | allocateur
00 | free list | liste des blocs libres
00 | first fit | premier ajustement
00 | best fit | meilleur ajustement
00 | boundary tag | étiquette de frontière
00 | internal fragmentation | fragmentation interne
00 | external fragmentation | fragmentation externe
00 | coalescing of free blocks | fusion des blocs libres
00 | reference counting | comptage de références
00 | reference count | compteur de références
00 | root set | ensemble des racines
00 | garbage | déchets
00 | garbage collection | ramasse-miettes
00 | mark-and-sweep | marquage-balayage
00 | tri-colour invariant | invariant tricolore
00 | copying collector | ramasse-miettes par copie
00 | forwarding pointer | pointeur de réacheminement
00 | generational collector | ramasse-miettes générationnel
00 | remembered set | ensemble mémorisé
00 | write barrier | barrière d'écriture
00 | white [object colour] | blanc
00 | grey [object colour] | gris
00 | black [object colour] | noir
00 | from-space | espace source
00 | to-space | espace destination
00 | nursery | pouponnière
00 | minor [collection] | mineure
00 | promotion [to the old generation] | promotion
00 | major [collection] | majeure
00 | monolithic kernel | noyau monolithique
00 | microkernel | micronoyau
00 | trap | déroutement
00 | hardware exception | exception matérielle
00 | interrupt vector | vecteur d'interruption
00 | timer interrupt | interruption d'horloge
00 | preemption | préemption
00 | process control block | bloc de contrôle de processus
00 | turnaround time | temps de séjour
00 | waiting time | temps d'attente
00 | response time | temps de réponse
00 | scheduling policy | politique d'ordonnancement
00 | first come first served | premier arrivé, premier servi
00 | shortest job first | plus court travail d'abord
00 | shortest remaining time first | plus court temps restant d'abord
00 | time slice | tranche de temps
00 | multilevel feedback queue | files multiniveaux à rétroaction
00 | fair-share scheduling | ordonnancement à parts équitables
00 | lottery scheduling | ordonnancement par loterie
00 | stride scheduling | ordonnancement par pas
00 | real-time scheduling | ordonnancement temps réel
00 | deadline | échéance
00 | rate-monotonic scheduling | ordonnancement à priorités monotones selon la fréquence
00 | earliest deadline first | échéance la plus proche d'abord
00 | stride | pas
00 | pass [stride scheduling counter] | passe
00 | virtual memory | mémoire virtuelle
00 | address space | espace d'adressage
00 | virtual address | adresse virtuelle
00 | physical address | adresse physique
00 | pages | pages
00 | page frames | cadres de page
00 | page table | table des pages
00 | page-table entries | entrées de la table des pages
00 | multi-level page table | table des pages multiniveau
00 | translation lookaside buffer | TLB (cache de traduction d'adresses)
00 | tlb reach | portée du TLB
00 | address-space identifier | identifiant d'espace d'adressage
00 | page fault | défaut de page
00 | demand paging | pagination à la demande
00 | optimal replacement | remplacement optimal
00 | clock algorithm | algorithme de l'horloge
00 | second-chance bit | bit de seconde chance
00 | belady's anomaly | anomalie de Belady
00 | stack algorithm | algorithme à pile
00 | working set | ensemble de travail
00 | thrashing | écroulement
00 | copy on write | copie sur écriture
00 | memory-mapped file | fichier projeté en mémoire
00 | paging | pagination
00 | sector | secteur
00 | disk block | bloc disque
00 | seek time | temps de recherche
00 | rotational latency | latence rotationnelle
00 | disk scheduling | ordonnancement du disque
00 | scan algorithm | algorithme de l'ascenseur (SCAN)
00 | erase block | bloc d'effacement
00 | flash translation layer | couche de traduction flash
00 | wear levelling | répartition de l'usure
00 | write amplification | amplification d'écriture
00 | superblock | superbloc
00 | block bitmap | table de bits des blocs
00 | inode table | table des inodes
00 | direct blocks | blocs directs
00 | indirect block | bloc indirect
00 | directory entry | entrée de répertoire
00 | crash consistency | cohérence après panne
00 | journaling | journalisation
00 | idempotent | idempotent
00 | log-structured file system | système de fichiers journalisé structuré en log
00 | segment cleaning | nettoyage de segments
00 | raid | RAID
00 | striping | entrelacement
00 | mirroring | mise en miroir
00 | parity block | bloc de parité
00 | shortest seek time first | plus court temps de recherche d'abord
00 | cleaning [of segments] | nettoyage
00 | safety property | propriété de sûreté
00 | liveness property | propriété de vivacité
00 | livelock | interblocage actif
00 | coffman conditions | conditions de Coffman
00 | resource-allocation graph | graphe d'allocation des ressources
00 | lock ordering | ordre d'acquisition des verrous
00 | safe state | état sûr
00 | banker's algorithm | algorithme du banquier
00 | deadlock detection | détection d'interblocage
00 | monitor | moniteur
00 | hoare semantics | sémantique de Hoare
00 | mesa semantics | sémantique de Mesa
00 | memory model | modèle mémoire
00 | sequential consistency | cohérence séquentielle
00 | read-modify-write operation | opération lecture-modification-écriture
00 | compare-and-swap | comparer-et-échanger
00 | acquire ordering | ordre acquisition
00 | release ordering | ordre libération
00 | lock-free | sans verrou
00 | wait-free | sans attente
00 | aba problem | problème ABA
00 | linearisable | linéarisable
00 | linearisation point | point de linéarisation
00 | system virtual machine | machine virtuelle système
00 | hypervisor | hyperviseur
00 | type-1 hypervisor | hyperviseur de type 1
00 | type-2 hypervisor | hyperviseur de type 2
00 | guest | invité
00 | sensitive instruction | instruction sensible
00 | privileged instruction | instruction privilégiée
00 | trap and emulate | déroutement et émulation
00 | binary translation | traduction binaire
00 | paravirtualisation | paravirtualisation
00 | nested paging | pagination imbriquée
00 | kernel namespace | espace de noms du noyau
00 | control group | groupe de contrôle
00 | resource limit | limite de ressources
00 | isolation boundary | frontière d'isolation
00 | turing machine | machine de Turing
00 | multi-tape turing machine | machine de Turing à plusieurs rubans
00 | primitive recursive functions | fonctions récursives primitives
00 | \(\mu\)-recursive functions | fonctions \(\mu\)-récursives
00 | ackermann function | fonction d'Ackermann
00 | church--turing thesis | thèse de Church--Turing
00 | universal turing machine | machine de Turing universelle
00 | decider | décideur
00 | halting problem | problème de l'arrêt
00 | many-one reduction | réduction many-one
00 | semantic [property] | sémantique
00 | non-trivial | non triviale
00 | post correspondence problem | problème de correspondance de Post
00 | busy beaver function | fonction du castor affairé
00 | halts | s'arrête
00 | primitive recursion | récursion primitive
00 | minimisation | minimisation
00 | recognises | reconnaît
00 | instance size | taille de l'instance
00 | time complexity class | classe de complexité en temps
00 | space complexity class | classe de complexité en espace
00 | class p | classe P
00 | verifier | vérificateur
00 | class np | classe NP
00 | nondeterministic turing machine | machine de Turing non déterministe
00 | self-reducible | autoréductible
00 | exp | EXP
00 | pspace | PSPACE
00 | tqbf | TQBF
00 | class l | classe L
00 | class nl | classe NL
00 | log-space reduction | réduction en espace logarithmique
00 | polynomial-time reduction | réduction polynomiale
00 | np-hard | NP-difficile
00 | np-complete | NP-complet
00 | independent set | ensemble indépendant
00 | clique | clique
00 | hamiltonian cycle | cycle hamiltonien
00 | subset sum problem | problème de la somme de sous-ensemble
00 | gadget | gadget
00 | co-np | co-NP
00 | 2-sat | 2-SAT
00 | strongly np-complete | fortement NP-complet
00 | approximation algorithm | algorithme d'approximation
00 | approximation ratio | facteur d'approximation
00 | maximal matching | couplage maximal
00 | set cover problem | problème de la couverture par ensembles
00 | metric travelling salesman problem | problème du voyageur de commerce métrique
00 | tree doubling | doublement de l'arbre
00 | inapproximability | inapproximabilité
00 | relaxed problem | problème relâché
00 | relaxation bound | borne de relaxation
00 | watched literals | littéraux surveillés
00 | solver implication graph | graphe d'implication du solveur
00 | conflict clause | clause de conflit
00 | clause learning | apprentissage de clauses
00 | unique implication point | point d'implication unique
00 | backjumping | retour arrière non chronologique
00 | cdcl solver | solveur CDCL
00 | horn clause | clause de Horn
00 | horn-sat | Horn-SAT
00 | forward chaining | chaînage avant
00 | local search | recherche locale
00 | 2-opt move | mouvement 2-opt
00 | walksat | WalkSAT
00 | self-information | information propre
00 | entropy of a source | entropie d'une source
00 | uniquely decodable | uniquement décodable
00 | kraft inequality | inégalité de Kraft
00 | binary symmetric channel | canal binaire symétrique
00 | channel capacity | capacité du canal
00 | repetition code | code à répétition
00 | hamming distance | distance de Hamming
00 | minimum distance | distance minimale
00 | error-correcting code | code correcteur d'erreurs
00 | linear code | code linéaire
00 | generator matrix | matrice génératrice
00 | parity-check matrix | matrice de contrôle
00 | syndrome | syndrome
00 | hamming code | code de Hamming
00 | sphere-packing bound | borne d'empilement des sphères
00 | perfect code | code parfait
00 | cyclic code | code cyclique
00 | reed--solomon code | code de Reed--Solomon
00 | block entropy | entropie par blocs
00 | rate [of a code] | rendement
00 | generator polynomial | polynôme générateur
00 | hoare triple | triplet de Hoare
00 | hoare logic | logique de Hoare
00 | assignment axiom | axiome de l'affectation
00 | rule of consequence | règle de conséquence
00 | weakest precondition | plus faible précondition
00 | strongest postcondition | plus forte postcondition
00 | annotated program | programme annoté
00 | verification conditions | conditions de vérification
00 | bit-blasting | bit-blasting
00 | kripke structure | structure de Kripke
00 | temporal logic | logique temporelle
00 | computation tree logic | logique arborescente (CTL)
00 | linear temporal logic | logique temporelle linéaire
00 | model checking | vérification de modèles
00 | counterexample trace | trace de contre-exemple
00 | state explosion | explosion combinatoire des états
00 | database page | page de base de données
00 | slotted page | page à emplacements
00 | record identifier | identifiant d'enregistrement
00 | buffer pool | réserve de tampons
00 | pin count | compteur d'épinglage
00 | dirty page | page modifiée
00 | b+ tree | arbre B+
00 | order [of a B+ tree] | ordre
00 | fill factor | taux de remplissage
00 | node split | éclatement de nœud
00 | bulk loading | chargement en masse
00 | static hashing | hachage statique
00 | extendible hashing | hachage extensible
00 | linear hashing | hachage linéaire
00 | log-structured merge tree | arbre LSM
00 | memtable | memtable
00 | sorted run | séquence triée
00 | read amplification | amplification de lecture
00 | clustered [index] | groupant
00 | secondary index | index secondaire
00 | covering [index] | couvrant
00 | slot array | tableau des emplacements
00 | directory [extendible hashing] | répertoire
00 | global depth | profondeur globale
00 | local depth | profondeur locale
00 | query plan | plan d'exécution
00 | physical operators | opérateurs physiques
00 | access path | chemin d'accès
00 | external merge sort | tri fusion externe
00 | nested-loop join | jointure par boucles imbriquées
00 | block nested-loop join | jointure par boucles imbriquées par blocs
00 | index nested-loop join | jointure par boucles imbriquées indexée
00 | sort--merge join | jointure tri--fusion
00 | hash join | jointure par hachage
00 | selectivity | sélectivité
00 | cardinality estimate | estimation de cardinalité
00 | equi-depth histogram | histogramme équi-profondeur
00 | left-deep plan | plan en profondeur à gauche
00 | cost-based optimiser | optimiseur fondé sur les coûts
00 | interesting order | ordre intéressant
00 | equi-width histogram | histogramme équi-largeur
00 | conflicting operations | opérations en conflit
00 | conflict serialisability | sérialisabilité par conflits
00 | precedence graph | graphe de précédence
00 | view serialisability | sérialisabilité par vues
00 | two-phase locking | verrouillage à deux phases
00 | strict two-phase locking | verrouillage à deux phases strict
00 | cascading abort | annulation en cascade
00 | recoverable schedule | exécution recouvrable
00 | wait-for graph | graphe d'attente
00 | wait--die | attendre--mourir
00 | wound--wait | blesser--attendre
00 | multiversion concurrency control | contrôle de concurrence multiversion
00 | snapshot isolation | isolation par instantané
00 | serialisable snapshot isolation | isolation par instantané sérialisable
00 | predicate lock | verrou de prédicat
00 | trigger | déclencheur
00 | write-ahead log | journal à écriture anticipée
00 | log sequence number | numéro de séquence du journal
00 | redo record | enregistrement de rétablissement
00 | undo record | enregistrement d'annulation
00 | checkpoint | point de contrôle
00 | lock point | point de verrouillage
00 | analysis [recovery phase] | analyse
00 | losers [transactions] | perdantes
00 | redo | rétablissement
00 | undo | annulation
00 | speed-up | accélération
00 | efficiency [parallel] | efficacité
00 | data parallelism | parallélisme de données
00 | task parallelism | parallélisme de tâches
00 | fork--join | fork--join
00 | work [total operations] | travail
00 | parallelism | parallélisme
00 | greedy scheduler | ordonnanceur glouton
00 | work stealing | vol de travail
00 | parallel reduction | réduction parallèle
00 | prefix sum | somme préfixe
00 | false sharing | faux partage
00 | simd | SIMD
00 | vectorisation | vectorisation
00 | distributed system | système distribué
00 | synchronous system | système synchrone
00 | asynchronous system | système asynchrone
00 | crash failure | panne franche
00 | omission failure | panne par omission
00 | byzantine failure | panne byzantine
00 | failure detector | détecteur de pannes
00 | two generals problem | problème des deux généraux
00 | remote procedure call | appel de procédure à distance
00 | stub | souche
00 | marshalling | sérialisation des arguments
00 | idempotent operation | opération idempotente
00 | at-least-once semantics | sémantique au moins une fois
00 | at-most-once semantics | sémantique au plus une fois
00 | happened-before relation | relation de précédence causale
00 | concurrent events | événements concurrents
00 | lamport clock | horloge de Lamport
00 | vector clock | horloge vectorielle
00 | causal delivery | livraison causale
00 | consistent cut | coupure cohérente
00 | channel state | état du canal
00 | global snapshot | instantané global
00 | chandy--lamport algorithm | algorithme de Chandy--Lamport
00 | replication [of data] | réplication
00 | primary--backup replication | réplication primaire--secondaire
00 | state-machine replication | réplication de machine à états
00 | consistency model | modèle de cohérence
00 | causal consistency | cohérence causale
00 | eventual consistency | cohérence à terme
00 | conflict-free replicated data type | type de données répliqué sans conflit
00 | write quorums | quorums d'écriture
00 | read quorums | quorums de lecture
00 | quorum | quorum
00 | consensus problem | problème du consensus
00 | partial synchrony | synchronie partielle
00 | raft | Raft
00 | election terms | mandats
00 | leader election | élection de chef
00 | replicated log | journal répliqué
00 | commit index | indice de validation
00 | log matching property | propriété de correspondance des journaux
00 | two-phase commit | validation à deux phases
00 | coordinator | coordinateur
00 | blocking protocol | protocole bloquant
00 | network partition | partition du réseau
00 | kerckhoffs's principle | principe de Kerckhoffs
00 | attack model | modèle d'attaque
00 | perfect secrecy | confidentialité parfaite
00 | computational security | sécurité calculatoire
00 | indistinguishability | indistinguabilité
00 | one-time pad | masque jetable
00 | block cipher | chiffrement par blocs
00 | round key | clé de tour
00 | aes | AES
00 | mode of operation | mode opératoire
00 | ecb mode | mode ECB
00 | cbc mode | mode CBC
00 | initialisation vector | vecteur d'initialisation
00 | ctr mode | mode CTR
00 | padding oracle | oracle de remplissage
00 | stream cipher | chiffrement par flot
00 | keystream | flot de clé
00 | nonce | nonce
00 | cryptographic hash function | fonction de hachage cryptographique
00 | preimage resistance | résistance à la préimage
00 | second-preimage resistance | résistance à la seconde préimage
00 | collision resistance | résistance aux collisions
00 | merkle--damgård construction | construction de Merkle--Damgård
00 | length-extension attack | attaque par extension de longueur
00 | message authentication code | code d'authentification de message
00 | hmac | HMAC
00 | authenticated encryption | chiffrement authentifié
00 | aead | AEAD
00 | public-key cryptography | cryptographie à clé publique
00 | diffie--hellman key exchange | échange de clés de Diffie--Hellman
00 | discrete-logarithm problem | problème du logarithme discret
00 | man-in-the-middle attack | attaque de l'homme du milieu
00 | rsa | RSA
00 | textbook rsa | RSA «~de manuel~»
00 | oaep | OAEP
00 | elliptic curve | courbe elliptique
00 | hash-then-sign | hacher puis signer
00 | schnorr signature | signature de Schnorr
00 | certificate chain | chaîne de certificats
00 | trust anchor | ancre de confiance
00 | revocation | révocation
00 | forward secrecy | confidentialité persistante
00 | password hashing | hachage des mots de passe
00 | key-derivation function | fonction de dérivation de clé
00 | threat model | modèle de menace
00 | asset | bien à protéger
00 | adversary | adversaire
00 | trust boundary | frontière de confiance
00 | attack surface | surface d'attaque
00 | stack smashing | écrasement de pile
00 | integer overflow vulnerability | vulnérabilité par dépassement d'entier
00 | stack canary | canari de pile
00 | address-space layout randomisation | distribution aléatoire de l'espace d'adressage (ASLR)
00 | non-executable memory | mémoire non exécutable
00 | control-flow integrity | intégrité du flot de contrôle
00 | parameterised query | requête paramétrée
00 | command injection | injection de commandes
00 | path traversal | traversée de répertoires
00 | input validation | validation des entrées
00 | output encoding | encodage des sorties
00 | cross-site scripting | script intersite (XSS)
00 | cross-site request forgery | falsification de requête intersite (CSRF)
00 | session token | jeton de session
00 | access-control matrix | matrice de contrôle d'accès
00 | access-control list | liste de contrôle d'accès
00 | capability [security] | capacité
00 | role-based access control | contrôle d'accès à base de rôles
00 | least privilege | moindre privilège
00 | privilege separation | séparation des privilèges
00 | confused deputy | adjoint confus
00 | requirement | exigence
00 | use case | cas d'utilisation
00 | uml class diagram | diagramme de classes UML
00 | sequence diagram | diagramme de séquence
00 | modularity | modularité
00 | coupling | couplage
00 | cohesion | cohésion
00 | information hiding | masquage de l'information
00 | dependency inversion | inversion des dépendances
00 | design pattern | patron de conception
00 | strategy pattern | patron stratégie
00 | observer pattern | patron observateur
00 | adapter pattern | patron adaptateur
00 | model--view--controller | modèle--vue--contrôleur
00 | integration test | test d'intégration
00 | test double | doublure de test
00 | metamorphic testing | test métamorphique
00 | shrinking | réduction
00 | mutation testing | test par mutation
00 | mutant | mutant
00 | mutation score | score de mutation
00 | equivalent mutant | mutant équivalent
00 | continuous integration | intégration continue
00 | code review | revue de code
00 | refactoring | réusinage
00 | characterisation test | test de caractérisation
00 | technical debt | dette technique
00 | homogeneous coordinates | coordonnées homogènes
00 | model transform | transformation de modèle
00 | view transform | transformation de vue
00 | projection matrix | matrice de projection
00 | perspective projection | projection perspective
00 | view frustum | pyramide de vue
00 | perspective division | division perspective
00 | rasterisation | rastérisation
00 | edge function | fonction d'arête
00 | top-left rule | règle haut-gauche
00 | depth buffer | tampon de profondeur
00 | back-face culling | élimination des faces arrière
00 | lambertian shading | ombrage lambertien
00 | gouraud shading | ombrage de Gouraud
00 | phong shading | ombrage de Phong
00 | ray tracing | lancer de rayons
00 | primary ray | rayon primaire
00 | shadow ray | rayon d'ombre
