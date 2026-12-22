# El terremoto de 1731 que fue un temporal

Los catálogos de terremotos dicen que un seísmo destruyó Agadir, en Marruecos, en 1731. Una carta escrita allí ese mes cuenta otra cosa: catorce días de tempestad, media ciudad en ruinas y todos los barcos del puerto perdidos. Ni una palabra de un temblor.

![Mapa de los lugares afectados en febrero de 1731](imagenes/mapa.png)

## La historia, en corto

**Lo que se creía.** El 29 de febrero de 1960 un terremoto arrasó Agadir. Al buscar antecedentes, los libros y los catálogos citan otro que la habría destruido en 1731. Algunos le dan intensidad IX, y con ese dato se estudia el peligro sísmico de la zona.

**Lo que dicen los papeles de 1731.** La *Gazeta de Lisboa* publicó el 10 de mayo de ese año una carta escrita en la propia ciudad, que entonces se llamaba Santa Cruz de Cabo de Guer:

> «Hemos tenido hasta hoy catorce días de tempestad [...] y algunos huracanes; por la violencia de los cuales se halla arruinada media ciudad [...]. Todos los navíos que se hallaban en este puerto se perdieron.»

La carta dice «se asegura» que murieron 2.000 personas. Es lo que se contaba, no un recuento. Otras dos cartas de Agadir, de abril y julio, hablan de la guerra por el trono y tampoco mencionan un terremoto.

**Hasta dónde llegó.** Esos mismos días el mar entró en el Algarve y se inundó la Aduana de Lisboa. La carta cuenta daños en Tenerife y La Palma. Y desde Cádiz escribieron, sin dar el día, que los vientos de tormenta habían destapado restos de un templo pagano, parte de una estatua y monedas. Creemos que son las ruinas de Sancti Petri, atribuidas al templo de Hércules.

**Cómo pasó de temporal a terremoto**

| Año | Quién | Qué dice |
| --- | --- | --- |
| 1731 | Carta de Agadir | Un temporal arruina media ciudad |
| 1780 | Raynal | Un temblor de tierra destruyó «una parte» |
| 1822 | Lesseps, en el *Journal des voyages* | Casi la misma frase |
| 1840 | Von Hoff, catálogo de terremotos | Un terremoto «asuela la ciudad»; cita la revista de 1822 |
| 2005 | El Mrabet, según quienes lo citan | Intensidad IX |

No sabemos por qué Raynal escribió «temblor de tierra». En las gacetas, justo después de la carta de Agadir viene el terremoto de Nápoles. Pudo mezclarlos, pero es una conjetura.

## Qué hay de nuevo

- **Qué ocurrió en realidad**, contado por quien estaba allí. No hemos encontrado a nadie que haya unido el terremoto con el temporal.
- **El error es más antiguo.** [Un estudio de 2026](https://link.springer.com/article/10.1007/s10950-025-10357-1) dice que la única fuente es la revista de 1822. La frase ya estaba en Raynal en 1780.
- **Cádiz.** La noticia holandesa que culpa al viento no aparece en los artículos españoles que hemos leído.

**Lo que ya se sabía:** Moreira y otros dudaron de este terremoto en 1993, el temporal de Portugal era conocido y Enrique Pérez Fernández ya había atribuido lo de Sancti Petri a un temporal.

## Qué es seguro y qué no

| Afirmación | Seguridad |
| --- | --- |
| Un temporal arruinó media Agadir en febrero de 1731 | 97 % |
| El «terremoto» es ese temporal, mal recordado | 85 % |
| La misma racha destapó las ruinas de Sancti Petri, en Cádiz | 80 % |
| Nadie lo había publicado | 85 % |

Son estimaciones nuestras, no cálculos. **Ningún especialista lo ha revisado todavía.** Otra inteligencia artificial, ChatGPT, intentó tumbarlo: no encontró nada que lo desmienta y da un 75 % a la segunda afirmación. Lo hizo antes de que apareciesen las cartas de abril y julio.

## Qué falta

- Leer la ficha de 1731 en los trabajos de El Mrabet (1991 y 2005), que solo conocemos por quienes lo citan.
- Ver el acta del Cabildo de Cádiz del 7-3-1731 (f. 128) y la carta de la Biblioteca Colombina (ms. 59-3-44, f. 25).
- Un documento canario de febrero de 1731.
- Una foto de la inscripción de la fortaleza de Agadir, que un estudio toma por la fecha del terremoto y otras fuentes fechan en 1746.

## Cómo se ha comprobado

1. Cada texto se leyó en la imagen de la página original.
2. Los principales se transcribieron otra vez a ciegas y se compararon: ninguna palabra distinta que cambie el sentido.
3. Se buscó si ya estaba publicado, en varios idiomas. [Aquí está dónde](datos/donde-se-ha-buscado.csv).
4. Se pidió a otra inteligencia artificial que lo tumbase, y se comprobaron sus objeciones.

## Qué hay aquí

| Archivo | Contenido |
| --- | --- |
| [informe.md](informe.md) | El informe completo, con lo que no cuadra |
| [transcripciones.md](transcripciones.md) | Textos originales y traducciones |
| [datos/testigos.csv](datos/testigos.csv) | Quién cuenta qué, dónde y cuándo |
| [datos/cadena-del-error.csv](datos/cadena-del-error.csv) | Cómo pasó el error de libro en libro |
| [datos/donde-se-ha-buscado.csv](datos/donde-se-ha-buscado.csv) | Dónde se ha buscado si era inédito |
| [imagenes/](imagenes) | Las páginas de 1731 a 1840 y el mapa |
| [FUENTES.md](FUENTES.md) | De dónde sale cada cosa |

## Repetir las cuentas

```sh
python3 scripts/comprobar.py
```

## In English

Earthquake catalogues list a destructive earthquake at Agadir, Morocco, in 1731 (intensity IX). A letter written there on 24 February 1731 describes a fourteen-day storm that ruined half the city and wrecked every ship in port, and mentions no tremor. Two later letters from the town, of 20 April and 15 July, mention none either. The same storm flooded the Algarve and Lisbon. The earliest mention of an earthquake we have found is Raynal (1780), repeated by the *Journal des voyages* (1822), which the catalogues cite. We put the chance that the earthquake is really this storm at 85%. Earlier authors had doubted the event, but we have found none who identified the storm. No specialist has reviewed this. Corrections are welcome.

## Licencia

Textos, datos y mapa: [CC BY 4.0](LICENSE). Imágenes: [FUENTES.md](FUENTES.md).

---

Anxo ([@jgs](https://github.com/jgs)) · Investigación hecha con Claude Opus 5.6, la inteligencia artificial de Anthropic · Diciembre de 2026
