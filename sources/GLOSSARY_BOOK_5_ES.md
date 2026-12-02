# Glossary — one-computer-science-book Book 5 in es

Drafted by `claude-haiku-5-5` (Haiku 5.5, effort medium) from the French glossary on 2026-11-29, one call per 120
lines, then reviewed by the coordinator (`claude-opus-5-5`) for the ambiguous lines. Every line is `00`; later books
inherit these lines. A note in brackets gives the sense; never print the note.

00 | compiler phase | fase de compilación
00 | front end | front end
00 | back end | back end
00 | token class | clase de token
00 | lexeme | lexema
00 | token | token
00 | scanner | analizador léxico
00 | span [of source text] | intervalo
00 | scanner generator | generador de analizadores léxicos
00 | maximal munch | munch máximo
00 | priority rule | regla de prioridad
00 | identifier | identificador
00 | abstract syntax tree | árbol de sintaxis abstracta
00 | nullable | anulable
00 | first set | conjunto PRIMERO
00 | follow set | conjunto SIGUIENTE
00 | predictive parsing table | tabla de análisis predictivo
00 | ll(1) grammar | gramática LL(1)
00 | left recursion | recursividad por la izquierda
00 | left factoring | factorización por la izquierda
00 | recursive descent | descenso recursivo
00 | binding power | poder de enlace
00 | precedence climbing | escalada de precedencias
00 | panic-mode recovery | recuperación en modo pánico
00 | synchronising token | token de sincronización
00 | shift--reduce parsing | análisis por desplazamiento-reducción
00 | handle [LR parsing] | manejador
00 | lr(0) item | ítem LR(0)
00 | item closure | clausura de ítems
00 | goto function | función goto
00 | viable prefix | prefijo viable
00 | lr(0) automaton | autómata LR(0)
00 | slr table | tabla SLR
00 | shift--reduce conflict | conflicto desplazamiento-reducción
00 | reduce--reduce conflict | conflicto reducción-reducción
00 | lr(1) item | ítem LR(1)
00 | lalr table | tabla LALR
00 | parser generator | generador de analizadores sintácticos
00 | reduce [LR action] | reducir
00 | accept [LR action] | aceptar
00 | tree-walking interpreter | intérprete por recorrido de árbol
00 | lexical scope | ámbito léxico
00 | dynamic scope | ámbito dinámico
00 | binding occurrence | ocurrencia ligadora
00 | name resolution | resolución de nombres
00 | static semantics | semántica estática
00 | type checking | comprobación de tipos
00 | error type | tipo error
00 | $\lambda$-terms | términos $\lambda$
00 | abstraction | abstracción
00 | $\alpha$-equivalent | $\alpha$-equivalentes
00 | capture-avoiding substitution | sustitución sin captura
00 | de bruijn | de Bruijn
00 | redex | redex
00 | $\beta$-reduction | $\beta$-reducción
00 | normal form | forma normal
00 | evaluation strategy | estrategia de evaluación
00 | normal-order reduction | reducción en orden normal
00 | call by name | llamada por nombre
00 | call by value | llamada por valor
00 | lazy evaluation | evaluación perezosa
00 | rewriting system | sistema de reescritura
00 | confluent | confluente
00 | church booleans | booleanos de Church
00 | church numeral | numeral de Church
00 | fixed-point combinator | combinador de punto fijo
00 | operational semantics | semántica operacional
00 | small-step semantics | semántica de pasos pequeños
00 | big-step semantics | semántica de pasos grandes
00 | term rewriting system | sistema de reescritura de términos
00 | locally confluent | localmente confluente
00 | terminating | terminante
00 | type system | sistema de tipos
00 | typing context | contexto de tipado
00 | typing judgement | juicio de tipado
00 | typing rule | regla de tipado
00 | typing derivation | derivación de tipado
00 | simply typed $\lambda$-calculus | $\lambda$-cálculo simplemente tipado
00 | safe [type system] | seguro
00 | progress | progreso
00 | preservation | preservación
00 | canonical forms | formas canónicas
00 | type variable | variable de tipo
00 | type scheme | esquema de tipo
00 | parametrically polymorphic | paramétricamente polimórfico
00 | let-polymorphism | polimorfismo del let
00 | type substitution | sustitución de tipos
00 | type equation | ecuación de tipos
00 | type inference | inferencia de tipos
00 | principal type | tipo principal
00 | curry--howard correspondence | correspondencia de Curry-Howard
00 | affine [type] | afín
00 | intermediate representation | representación intermedia
00 | three-address code | código de tres direcciones
00 | temporary | temporal
00 | quadruple | cuádruplo
00 | jumping code | código de saltos
00 | label generation | generación de etiquetas
00 | back-patching | reparación hacia atrás
00 | basic block | bloque básico
00 | leader [of a basic block] | líder
00 | instruction selection | selección de instrucciones
00 | code generator | generador de código
00 | tile [instruction selection] | baldosa
00 | naive allocator | asignador ingenuo
00 | addresses [three-address code operands] | direcciones
00 | virtual registers | registros virtuales
00 | layout [of a stack frame] | disposición
00 | optimal tiling | mosaico óptimo
00 | commutes | conmutan
00 | dataflow lattice | retículo de flujo de datos
00 | transfer function | función de transferencia
00 | monotone framework | marco monótono
00 | fixed point | punto fijo
00 | least fixed point | menor punto fijo
00 | worklist algorithm | algoritmo de lista de trabajo
00 | live [variable] | viva
00 | definition [of a variable in dataflow] | definición
00 | static single assignment form | forma de asignación única estática
00 | $\phi$-function | función $\phi$
00 | dominates | domina
00 | dominance frontier | frontera de dominancia
00 | constant propagation | propagación de constantes
00 | constant folding | plegado de constantes
00 | copy propagation | propagación de copias
00 | value numbering | numeración de valores
00 | dead code | código muerto
00 | register allocation | asignación de registros
00 | interference graph | grafo de interferencia
00 | spilled | desbordado
00 | register coalescing | fusión de registros
00 | backward [analysis] | hacia atrás
00 | liveness | viveza
00 | reaches [a definition reaches] | alcanza
00 | strictly [dominates] | estrictamente
00 | immediate dominator | dominador inmediato
00 | iterated [dominance frontier] | frontera de dominancia iterada
00 | available [expression] | disponible
00 | dead-code elimination | eliminación de código muerto
00 | interfere | interfieren
00 | spill cost | coste de desbordamiento
00 | allocator | asignador
00 | free list | lista de bloques libres
00 | first fit | primer ajuste
00 | best fit | mejor ajuste
00 | boundary tag | etiqueta de frontera
00 | internal fragmentation | fragmentación interna
00 | external fragmentation | fragmentación externa
00 | coalescing of free blocks | fusión de bloques libres
00 | reference counting | conteo de referencias
00 | reference count | contador de referencias
00 | root set | conjunto de raíces
00 | garbage | basura
00 | garbage collection | recolección de basura
00 | mark-and-sweep | marcado y barrido
00 | tri-colour invariant | invariante tricolor
00 | copying collector | recolector por copia
00 | forwarding pointer | puntero de reenvío
00 | generational collector | recolector generacional
00 | remembered set | conjunto recordado
00 | write barrier | barrera de escritura
00 | white [object colour] | blanco
00 | grey [object colour] | gris
00 | black [object colour] | negro
00 | from-space | espacio origen
00 | to-space | espacio destino
00 | nursery | guardería
00 | minor [collection] | menor
00 | promotion [to the old generation] | promoción
00 | major [collection] | mayor
00 | monolithic kernel | núcleo monolítico
00 | microkernel | micronúcleo
00 | trap | trampa
00 | hardware exception | excepción hardware
00 | interrupt vector | vector de interrupciones
00 | timer interrupt | interrupción de temporizador
00 | preemption | expropiación
00 | process control block | bloque de control de proceso
00 | turnaround time | tiempo de retorno
00 | waiting time | tiempo de espera
00 | response time | tiempo de respuesta
00 | scheduling policy | política de planificación
00 | first come first served | primero en llegar, primero en servirse
00 | shortest job first | el trabajo más corto primero
00 | shortest remaining time first | el tiempo restante más corto primero
00 | time slice | cuanto de tiempo
00 | multilevel feedback queue | colas multinivel con realimentación
00 | fair-share scheduling | planificación de reparto equitativo
00 | lottery scheduling | planificación por lotería
00 | stride scheduling | planificación por zancada
00 | real-time scheduling | planificación en tiempo real
00 | deadline | plazo límite
00 | rate-monotonic scheduling | planificación monótona por frecuencia
00 | earliest deadline first | el plazo más próximo primero
00 | stride | zancada
00 | pass [stride scheduling counter] | pase
00 | virtual memory | memoria virtual
00 | address space | espacio de direcciones
00 | virtual address | dirección virtual
00 | physical address | dirección física
00 | pages | páginas
00 | page frames | marcos de página
00 | page table | tabla de páginas
00 | page-table entries | entradas de la tabla de páginas
00 | multi-level page table | tabla de páginas multinivel
00 | translation lookaside buffer | búfer de traducción adelantada
00 | tlb reach | alcance del TLB
00 | address-space identifier | identificador de espacio de direcciones
00 | page fault | fallo de página
00 | demand paging | paginación por demanda
00 | optimal replacement | reemplazo óptimo
00 | clock algorithm | algoritmo del reloj
00 | second-chance bit | bit de segunda oportunidad
00 | belady's anomaly | anomalía de Belady
00 | stack algorithm | algoritmo de pila
00 | working set | conjunto de trabajo
00 | thrashing | hiperpaginación
00 | copy on write | copia en escritura
00 | memory-mapped file | archivo proyectado en memoria
00 | paging | paginación
00 | sector | sector
00 | disk block | bloque de disco
00 | seek time | tiempo de búsqueda
00 | rotational latency | latencia rotacional
00 | disk scheduling | planificación de disco
00 | scan algorithm | algoritmo de barrido
00 | erase block | bloque de borrado
00 | flash translation layer | capa de traducción flash
00 | wear levelling | nivelación de desgaste
00 | write amplification | amplificación de escritura
00 | superblock | superbloque
00 | block bitmap | mapa de bits de bloques
00 | inode table | tabla de inodos
00 | direct blocks | bloques directos
00 | indirect block | bloque indirecto
00 | directory entry | entrada de directorio
00 | crash consistency | consistencia ante fallos
00 | journaling | journaling
00 | idempotent | idempotente
00 | log-structured file system | sistema de archivos estructurado en registro
00 | segment cleaning | limpieza de segmentos
00 | raid | RAID
00 | striping | entrelazado
00 | mirroring | espejado
00 | parity block | bloque de paridad
00 | shortest seek time first | búsqueda del menor tiempo de posicionamiento primero
00 | cleaning [of segments] | limpieza
00 | safety property | propiedad de seguridad
00 | liveness property | propiedad de vivacidad
00 | livelock | interbloqueo activo
00 | coffman conditions | condiciones de Coffman
00 | resource-allocation graph | grafo de asignación de recursos
00 | lock ordering | orden de adquisición de cerrojos
00 | safe state | estado seguro
00 | banker's algorithm | algoritmo del banquero
00 | deadlock detection | detección de interbloqueos
00 | monitor | monitor
00 | hoare semantics | semántica de Hoare
00 | mesa semantics | semántica de Mesa
00 | memory model | modelo de memoria
00 | sequential consistency | consistencia secuencial
00 | read-modify-write operation | operación leer-modificar-escribir
00 | compare-and-swap | comparar e intercambiar
00 | acquire ordering | orden de adquisición
00 | release ordering | orden de liberación
00 | lock-free | sin cerrojos
00 | wait-free | sin espera
00 | aba problem | problema ABA
00 | linearisable | linealizable
00 | linearisation point | punto de linealización
00 | system virtual machine | máquina virtual de sistema
00 | hypervisor | hipervisor
00 | type-1 hypervisor | hipervisor de tipo 1
00 | type-2 hypervisor | hipervisor de tipo 2
00 | guest | huésped
00 | sensitive instruction | instrucción sensible
00 | privileged instruction | instrucción privilegiada
00 | trap and emulate | captura y emulación
00 | binary translation | traducción binaria
00 | paravirtualisation | paravirtualización
00 | nested paging | paginación anidada
00 | kernel namespace | espacio de nombres del núcleo
00 | control group | grupo de control
00 | resource limit | límite de recursos
00 | isolation boundary | frontera de aislamiento
00 | turing machine | máquina de Turing
00 | multi-tape turing machine | máquina de Turing de varias cintas
00 | primitive recursive functions | funciones recursivas primitivas
00 | \(\mu\)-recursive functions | funciones μ-recursivas
00 | ackermann function | función de Ackermann
00 | church--turing thesis | tesis de Church-Turing
00 | universal turing machine | máquina de Turing universal
00 | decider | decisor
00 | halting problem | problema de la parada
00 | many-one reduction | reducción muchos-uno
00 | semantic [property] | semántica
00 | non-trivial | no trivial
00 | post correspondence problem | problema de la correspondencia de Post
00 | busy beaver function | función del castor ocupado
00 | halts | para
00 | primitive recursion | recursión primitiva
00 | minimisation | minimización
00 | recognises | reconoce
00 | instance size | tamaño de la instancia
00 | time complexity class | clase de complejidad temporal
00 | space complexity class | clase de complejidad espacial
00 | class p | clase P
00 | verifier | verificador
00 | class np | clase NP
00 | nondeterministic turing machine | máquina de Turing no determinista
00 | self-reducible | autorreducible
00 | exp | EXP
00 | pspace | PSPACE
00 | tqbf | TQBF
00 | class l | clase L
00 | class nl | clase NL
00 | log-space reduction | reducción en espacio logarítmico
00 | polynomial-time reduction | reducción en tiempo polinomial
00 | np-hard | NP-difícil
00 | np-complete | NP-completo
00 | independent set | conjunto independiente
00 | clique | clique
00 | hamiltonian cycle | ciclo hamiltoniano
00 | subset sum problem | problema de la suma de subconjuntos
00 | gadget | gadget
00 | co-np | co-NP
00 | 2-sat | 2-SAT
00 | strongly np-complete | fuertemente NP-completo
00 | approximation algorithm | algoritmo de aproximación
00 | approximation ratio | razón de aproximación
00 | maximal matching | emparejamiento maximal
00 | set cover problem | problema de cubrimiento de conjuntos
00 | metric travelling salesman problem | problema del viajante métrico
00 | tree doubling | duplicación del árbol
00 | inapproximability | inaproximabilidad
00 | relaxed problem | problema relajado
00 | relaxation bound | cota de relajación
00 | watched literals | literales vigilados
00 | solver implication graph | grafo de implicación del solucionador
00 | conflict clause | cláusula de conflicto
00 | clause learning | aprendizaje de cláusulas
00 | unique implication point | punto de implicación única
00 | backjumping | retroceso no cronológico
00 | cdcl solver | solucionador CDCL
00 | horn clause | cláusula de Horn
00 | horn-sat | Horn-SAT
00 | forward chaining | encadenamiento hacia adelante
00 | local search | búsqueda local
00 | 2-opt move | movimiento 2-opt
00 | walksat | WalkSAT
00 | self-information | autoinformación
00 | entropy of a source | entropía de una fuente
00 | uniquely decodable | unívocamente decodificable
00 | kraft inequality | desigualdad de Kraft
00 | binary symmetric channel | canal binario simétrico
00 | channel capacity | capacidad del canal
00 | repetition code | código de repetición
00 | hamming distance | distancia de Hamming
00 | minimum distance | distancia mínima
00 | error-correcting code | código correector de errores
00 | linear code | código lineal
00 | generator matrix | matriz generadora
00 | parity-check matrix | matriz de control de paridad
00 | syndrome | síndrome
00 | hamming code | código de Hamming
00 | sphere-packing bound | cota de empaquetamiento de esferas
00 | perfect code | código perfecto
00 | cyclic code | código cíclico
00 | reed--solomon code | código de Reed–Solomon
00 | block entropy | entropía por bloques
00 | rate [of a code] | tasa
00 | generator polynomial | polinomio generador
00 | hoare triple | triple de Hoare
00 | hoare logic | lógica de Hoare
00 | assignment axiom | axioma de asignación
00 | rule of consequence | regla de consecuencia
00 | weakest precondition | precondición más débil
00 | strongest postcondition | postcondición más fuerte
00 | annotated program | programa anotado
00 | verification conditions | condiciones de verificación
00 | bit-blasting | bit-blasting
00 | kripke structure | estructura de Kripke
00 | temporal logic | lógica temporal
00 | computation tree logic | lógica de árboles de cómputo
00 | linear temporal logic | lógica temporal lineal
00 | model checking | verificación de modelos
00 | counterexample trace | traza de contraejemplo
00 | state explosion | explosión de estados
00 | database page | página de base de datos
00 | slotted page | página con ranuras
00 | record identifier | identificador de registro
00 | buffer pool | grupo de búferes
00 | pin count | contador de fijación
00 | dirty page | página sucia
00 | b+ tree | árbol B+
00 | order [of a B+ tree] | orden
00 | fill factor | factor de llenado
00 | node split | división de nodo
00 | bulk loading | carga masiva
00 | static hashing | hashing estático
00 | extendible hashing | hashing extensible
00 | linear hashing | hashing lineal
00 | log-structured merge tree | árbol de fusión estructurado por registros
00 | memtable | memtable
00 | sorted run | secuencia ordenada
00 | read amplification | amplificación de lectura
00 | clustered [index] | índice agrupado
00 | secondary index | índice secundario
00 | covering [index] | índice cubriente
00 | slot array | arreglo de ranuras
00 | directory [extendible hashing] | directorio
00 | global depth | profundidad global
00 | local depth | profundidad local
00 | query plan | plan de consulta
00 | physical operators | operadores físicos
00 | access path | camino de acceso
00 | external merge sort | ordenación externa por mezcla
00 | nested-loop join | reunión por bucles anidados
00 | block nested-loop join | reunión por bucles anidados por bloques
00 | index nested-loop join | reunión por bucles anidados indexada
00 | sort--merge join | reunión por ordenación y mezcla
00 | hash join | reunión por hashing
00 | selectivity | selectividad
00 | cardinality estimate | estimación de cardinalidad
00 | equi-depth histogram | histograma de profundidad equitativa
00 | left-deep plan | plan de profundidad izquierda
00 | cost-based optimiser | optimizador basado en costos
00 | interesting order | orden interesante
00 | equi-width histogram | histograma de anchura equitativa
00 | conflicting operations | operaciones en conflicto
00 | conflict serialisability | seriabilidad por conflictos
00 | precedence graph | grafo de precedencia
00 | view serialisability | seriabilidad por vistas
00 | two-phase locking | bloqueo de dos fases
00 | strict two-phase locking | bloqueo de dos fases estricto
00 | cascading abort | aborto en cascada
00 | recoverable schedule | planificación recuperable
00 | wait-for graph | grafo de espera
00 | wait--die | esperar–morir
00 | wound--wait | herir–esperar
00 | multiversion concurrency control | control de concurrencia multiversión
00 | snapshot isolation | aislamiento por instantánea
00 | serialisable snapshot isolation | aislamiento por instantánea serializable
00 | predicate lock | cerrojo de predicado
00 | trigger | disparador
00 | write-ahead log | registro de escritura anticipada
00 | log sequence number | número de secuencia del registro
00 | redo record | registro de rehacer
00 | undo record | registro de deshacer
00 | checkpoint | punto de control
00 | lock point | punto de bloqueo
00 | analysis [recovery phase] | análisis
00 | losers [transactions] | transacciones perdedoras
00 | redo | rehacer
00 | undo | deshacer
00 | speed-up | aceleración
00 | efficiency [parallel] | eficiencia
00 | data parallelism | paralelismo de datos
00 | task parallelism | paralelismo de tareas
00 | fork--join | fork–join
00 | work [total operations] | trabajo
00 | parallelism | paralelismo
00 | greedy scheduler | planificador voraz
00 | work stealing | robo de trabajo
00 | parallel reduction | reducción paralela
00 | prefix sum | suma de prefijos
00 | false sharing | falso compartido
00 | simd | SIMD
00 | vectorisation | vectorización
00 | distributed system | sistema distribuido
00 | synchronous system | sistema síncrono
00 | asynchronous system | sistema asíncrono
00 | crash failure | fallo de parada
00 | omission failure | fallo por omisión
00 | byzantine failure | fallo bizantino
00 | failure detector | detector de fallos
00 | two generals problem | problema de los dos generales
00 | remote procedure call | llamada a procedimiento remoto
00 | stub | resguardo
00 | marshalling | serialización de argumentos
00 | idempotent operation | operación idempotente
00 | at-least-once semantics | semántica de al menos una vez
00 | at-most-once semantics | semántica de como máximo una vez
00 | happened-before relation | relación de ocurre-antes
00 | concurrent events | eventos concurrentes
00 | lamport clock | reloj de Lamport
00 | vector clock | reloj vectorial
00 | causal delivery | entrega causal
00 | consistent cut | corte consistente
00 | channel state | estado del canal
00 | global snapshot | instantánea global
00 | chandy--lamport algorithm | algoritmo de Chandy-Lamport
00 | replication [of data] | replicación
00 | primary--backup replication | replicación primario-respaldo
00 | state-machine replication | replicación de máquina de estados
00 | consistency model | modelo de consistencia
00 | causal consistency | consistencia causal
00 | eventual consistency | consistencia eventual
00 | conflict-free replicated data type | tipo de datos replicado libre de conflictos
00 | write quorums | quórums de escritura
00 | read quorums | quórums de lectura
00 | quorum | quórum
00 | consensus problem | problema del consenso
00 | partial synchrony | sincronía parcial
00 | raft | Raft
00 | election terms | mandatos de elección
00 | leader election | elección de líder
00 | replicated log | registro replicado
00 | commit index | índice de confirmación
00 | log matching property | propiedad de correspondencia de registros
00 | two-phase commit | confirmación en dos fases
00 | coordinator | coordinador
00 | blocking protocol | protocolo bloqueante
00 | network partition | partición de red
00 | kerckhoffs's principle | principio de Kerckhoffs
00 | attack model | modelo de ataque
00 | perfect secrecy | secreto perfecto
00 | computational security | seguridad computacional
00 | indistinguishability | indistinguibilidad
00 | one-time pad | bloc de un solo uso
00 | block cipher | cifrado por bloques
00 | round key | clave de ronda
00 | aes | AES
00 | mode of operation | modo de operación
00 | ecb mode | modo ECB
00 | cbc mode | modo CBC
00 | initialisation vector | vector de inicialización
00 | ctr mode | modo CTR
00 | padding oracle | oráculo de relleno
00 | stream cipher | cifrado de flujo
00 | keystream | flujo de claves
00 | nonce | nonce
00 | cryptographic hash function | función hash criptográfica
00 | preimage resistance | resistencia a la preimagen
00 | second-preimage resistance | resistencia a la segunda preimagen
00 | collision resistance | resistencia a colisiones
00 | merkle--damgård construction | construcción de Merkle-Damgård
00 | length-extension attack | ataque por extensión de longitud
00 | message authentication code | código de autenticación de mensajes
00 | hmac | HMAC
00 | authenticated encryption | cifrado autenticado
00 | aead | AEAD
00 | public-key cryptography | criptografía de clave pública
00 | diffie--hellman key exchange | intercambio de claves Diffie-Hellman
00 | discrete-logarithm problem | problema del logaritmo discreto
00 | man-in-the-middle attack | ataque del hombre en el medio
00 | rsa | RSA
00 | textbook rsa | RSA «de libro de texto»
00 | oaep | OAEP
00 | elliptic curve | curva elíptica
00 | hash-then-sign | hash-then-sign
00 | schnorr signature | firma de Schnorr
00 | certificate chain | cadena de certificados
00 | trust anchor | ancla de confianza
00 | revocation | revocación
00 | forward secrecy | secreto hacia adelante
00 | password hashing | hash de contraseñas
00 | key-derivation function | función de derivación de claves
00 | threat model | modelo de amenazas
00 | asset | activo
00 | adversary | adversario
00 | trust boundary | frontera de confianza
00 | attack surface | superficie de ataque
00 | stack smashing | desbordamiento de pila
00 | integer overflow vulnerability | vulnerabilidad por desbordamiento de entero
00 | stack canary | canario de pila
00 | address-space layout randomisation | aleatorización del diseño del espacio de direcciones
00 | non-executable memory | memoria no ejecutable
00 | control-flow integrity | integridad del flujo de control
00 | parameterised query | consulta parametrizada
00 | command injection | inyección de comandos
00 | path traversal | recorrido de directorios
00 | input validation | validación de entradas
00 | output encoding | codificación de salidas
00 | cross-site scripting | cross-site scripting
00 | cross-site request forgery | falsificación de petición en sitios cruzados
00 | session token | token de sesión
00 | access-control matrix | matriz de control de acceso
00 | access-control list | lista de control de acceso
00 | capability [security] | capacidad
00 | role-based access control | control de acceso basado en roles
00 | least privilege | mínimo privilegio
00 | privilege separation | separación de privilegios
00 | confused deputy | diputado confuso
00 | requirement | requisito
00 | use case | caso de uso
00 | uml class diagram | diagrama de clases UML
00 | sequence diagram | diagrama de secuencia
00 | modularity | modularidad
00 | coupling | acoplamiento
00 | cohesion | cohesión
00 | information hiding | ocultación de información
00 | dependency inversion | inversión de dependencias
00 | design pattern | patrón de diseño
00 | strategy pattern | patrón estrategia
00 | observer pattern | patrón observador
00 | adapter pattern | patrón adaptador
00 | model--view--controller | modelo-vista-controlador
00 | integration test | prueba de integración
00 | test double | doble de prueba
00 | metamorphic testing | pruebas metamórficas
00 | shrinking | reducción
00 | mutation testing | pruebas de mutación
00 | mutant | mutante
00 | mutation score | puntuación de mutación
00 | equivalent mutant | mutante equivalente
00 | continuous integration | integración continua
00 | code review | revisión de código
00 | refactoring | refactorización
00 | characterisation test | prueba de caracterización
00 | technical debt | deuda técnica
00 | homogeneous coordinates | coordenadas homogéneas
00 | model transform | transformación de modelo
00 | view transform | transformación de vista
00 | projection matrix | matriz de proyección
00 | perspective projection | proyección perspectiva
00 | view frustum | pirámide de visión
00 | perspective division | división perspectiva
00 | rasterisation | rasterización
00 | edge function | función de arista
00 | top-left rule | regla superior izquierda
00 | depth buffer | búfer de profundidad
00 | back-face culling | eliminación de caras traseras
00 | lambertian shading | sombreado lambertiano
00 | gouraud shading | sombreado de Gouraud
00 | phong shading | sombreado de Phong
00 | ray tracing | trazado de rayos
00 | primary ray | rayo primario
00 | shadow ray | rayo de sombra
